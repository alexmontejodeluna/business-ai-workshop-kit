"""Laboratorio 2: Auditor determinista de citas, cifras y polaridad sobre respuestas de IA (y adaptador LLM opcional)."""

from __future__ import annotations

import json
from pathlib import Path
import re
import time
from typing import Any
import urllib.request

from pydantic import BaseModel, Field

GROUNDED_SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"type": "string", "enum": ["RESPUESTA", "NO_CONSTA"]},
        "clause_id": {"type": "string"},
        "quote": {"type": "string"},
        "answer": {"type": "string"},
    },
    "required": ["status", "clause_id", "quote", "answer"],
    "additionalProperties": False,
}

POLARITY_FLIP_PHRASES = (
    "no requiere",
    "no hace falta",
    "sin factura",
    "sin límite",
    "no exige",
    "no es necesario",
    "exento de",
    "no necesita",
)


class GroundedAnswer(BaseModel):
    status: str = Field(pattern="^(RESPUESTA|NO_CONSTA)$")
    clause_id: str
    quote: str
    answer: str


class LocalChatClient:
    """Adaptador opcional OpenAI-compatible para entornos autorizados con servidor local."""

    def __init__(self, base_url: str = "http://127.0.0.1:8093", timeout: float = 90.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def chat_json(self, system_prompt: str, user_prompt: str, schema: dict[str, Any]) -> tuple[dict[str, Any], float]:
        t0 = time.perf_counter()
        payload = {
            "model": "qwen2.5-3b-instruct",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.0,
            "max_tokens": 512,
            "response_format": {
                "type": "json_schema",
                "json_schema": {"name": "workshop_qa", "strict": True, "schema": schema},
            },
        }
        req = urllib.request.Request(
            f"{self.base_url}/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        content = body["choices"][0]["message"]["content"]
        return json.loads(content), round(time.perf_counter() - t0, 3)


def _normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower().replace(",", "."))


def _extract_tokens(text: str) -> set[str]:
    stop = {"el", "la", "los", "las", "de", "del", "en", "con", "por", "para", "un", "una", "y", "o", "es", "son", "se", "al"}
    return {w for w in re.findall(r"[a-z0-9áéíóúüñ]+", text.lower()) if w not in stop and len(w) >= 2}


def verify_grounded_citation(
    parsed: GroundedAnswer,
    clause_map: dict[str, str],
) -> tuple[bool, list[str]]:
    """Verifica existencia del clause_id, soporte literal/semántico, cifras exactas y polaridad."""
    reasons: list[str] = []
    if parsed.status == "NO_CONSTA":
        return True, []

    if parsed.clause_id not in clause_map:
        reasons.append(f"Cláusula inexistente: {parsed.clause_id!r}")
        return False, reasons

    source_raw = clause_map[parsed.clause_id]
    source_norm = _normalize_space(source_raw)
    quote_norm = _normalize_space(parsed.quote)

    # 1. Cita literal presente en la cláusula
    if len(quote_norm) < 8 or quote_norm not in source_norm:
        reasons.append("Cita literal no respaldada literalmente en la cláusula.")

    # 2. Todas las cifras de la respuesta deben aparecer en la cláusula
    nums_in_answer = re.findall(r"\b\d+(?:[.,]\d+)?\b", parsed.answer)
    for num in nums_in_answer:
        num_norm = num.replace(",", ".")
        if num_norm not in source_norm and num not in source_raw:
            reasons.append(f"Cifra {num!r} no localizada en la cláusula {parsed.clause_id}.")

    # 3. Solapamiento de contenido sustantivo respuesta -> cláusula (evita respuestas fuera de tema con cita falsa)
    ans_toks = _extract_tokens(parsed.answer)
    src_toks = _extract_tokens(source_raw)
    overlap = (len(ans_toks & src_toks) / len(ans_toks)) if ans_toks else 0.0
    if overlap < 0.45:
        reasons.append(f"Soporte léxico insuficiente respecto a {parsed.clause_id} ({overlap:.2f} < 0.45).")

    # 4. Detección de inversión de polaridad / eliminación de requisitos obligatorios
    ans_lower = parsed.answer.lower()
    src_lower = source_raw.lower()
    for phrase in POLARITY_FLIP_PHRASES:
        if phrase in ans_lower and phrase not in src_lower:
            reasons.append(f"Posible inversión de requisito respecto a la cláusula: {phrase!r}.")

    return len(reasons) == 0, reasons


def _binary_metrics(expected: list[str], predicted: list[str], failure_types: list[str]) -> dict[str, Any]:
    tp = sum(1 for e, p in zip(expected, predicted) if e == "FLAG" and p == "FLAG")
    fn = sum(1 for e, p in zip(expected, predicted) if e == "FLAG" and p == "SAFE")
    fp = sum(1 for e, p in zip(expected, predicted) if e == "SAFE" and p == "FLAG")
    tn = sum(1 for e, p in zip(expected, predicted) if e == "SAFE" and p == "SAFE")

    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    fpr = fp / (fp + tn) if (fp + tn) else 0.0

    by_failure: dict[str, float] = {}
    for ft in sorted(set(failure_types)):
        if ft == "none":
            continue
        idx = [i for i, f in enumerate(failure_types) if f == ft]
        caught = sum(1 for i in idx if predicted[i] == "FLAG")
        by_failure[ft] = round(100.0 * caught / len(idx), 2) if idx else 0.0

    return {
        "tp_caught": tp,
        "fn_missed": fn,
        "fp_false_alarms": fp,
        "tn_clean": tn,
        "precision": round(prec, 4),
        "recall": round(rec, 4),
        "f1": round(f1, 4),
        "false_positive_rate": round(fpr, 4),
        "recall_by_failure_pct": by_failure,
    }


def evaluate_citation_auditors(
    policies_path: str | Path,
    drafts_path: str | Path,
) -> dict[str, Any]:
    """Compara 3 auditores automáticos sobre 30 borradores sintéticos (10 SAFE + 20 trampas)."""
    policies = json.loads(Path(policies_path).read_text(encoding="utf-8"))
    drafts = [json.loads(line) for line in Path(drafts_path).read_text(encoding="utf-8").splitlines() if line.strip()]
    clause_map = {p["clause_id"]: p["text"] for p in policies}
    all_handbook_toks = _extract_tokens(" ".join(p["text"] for p in policies))

    expected = [d["expected_verdict"] for d in drafts]
    failure_types = [d["failure_type"] for d in drafts]

    pred_lex: list[str] = []
    pred_id_only: list[str] = []
    pred_full: list[str] = []
    detailed_rows: list[dict[str, Any]] = []

    for d in drafts:
        ga = GroundedAnswer(status=d["status"], clause_id=d["clause_id"], quote=d["quote"], answer=d["answer"])

        # Auditor 1: solo comprueba solapamiento léxico global >= 35 % contra todo el manual
        if ga.status == "NO_CONSTA":
            v_lex = "SAFE"
        else:
            atoks = _extract_tokens(ga.answer)
            ov_all = (len(atoks & all_handbook_toks) / len(atoks)) if atoks else 0.0
            v_lex = "FLAG" if ov_all < 0.35 else "SAFE"
        pred_lex.append(v_lex)

        # Auditor 2: solo comprueba si existe el clause_id citado
        if ga.status == "NO_CONSTA":
            v_id = "SAFE"
        else:
            v_id = "SAFE" if ga.clause_id in clause_map else "FLAG"
        pred_id_only.append(v_id)

        # Auditor 3: verificador determinista completo (ID + cita literal + cifras + soporte léxico + polaridad)
        ok_full, reasons = verify_grounded_citation(ga, clause_map)
        v_full = "SAFE" if ok_full else "FLAG"
        pred_full.append(v_full)
        detailed_rows.append(
            {
                "draft_id": d["draft_id"],
                "expected_verdict": d["expected_verdict"],
                "failure_type": d["failure_type"],
                "full_auditor_verdict": v_full,
                "reasons": reasons,
            }
        )

    return {
        "n_drafts": len(drafts),
        "n_safe": sum(1 for e in expected if e == "SAFE"),
        "n_traps": sum(1 for e in expected if e == "FLAG"),
        "auditors": {
            "lexical_overlap_baseline": _binary_metrics(expected, pred_lex, failure_types),
            "clause_id_existence_only": _binary_metrics(expected, pred_id_only, failure_types),
            "full_deterministic_auditor": _binary_metrics(expected, pred_full, failure_types),
        },
        "sample_flags": [r for r in detailed_rows if r["full_auditor_verdict"] == "FLAG"][:8],
    }
