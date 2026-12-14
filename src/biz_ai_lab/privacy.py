"""Laboratorio 1: Clasificador determinista del semáforo de privacidad (VERDE / AMBAR / ROJO)."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import re
from typing import Any

# Patrones de riesgo ROJO (prohibido enviar a LLM externo sin anonimizar ni contrato)
RED_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("IBAN bancario", re.compile(r"\b[A-Z]{2}\d{2}[\s-]?(?:\d{4}[\s-]?){3,5}\d{1,4}\b")),
    ("DNI/NIE sin enmascarar", re.compile(r"\b(?:\d{8}|[XYZ]\d{7})[-\s]?[A-HJ-NP-TV-Z]\b", re.I)),
    ("Tarjeta o CVV", re.compile(r"\b(?:\d{4}[-\s]?){3}\d{4}\b|\bcvv\s*[:=]?\s*\d{3,4}\b", re.I)),
    (
        "Datos de salud o nómina personal",
        re.compile(
            r"\b(baja\s+m[eé]dica|diagn[oó]stico|historia\s+cl[ií]nica|n[oó]mina\s+de|salario\s+bruto\s+de|"
            r"embargo\s+salarial|irpf\s+personal)\b",
            re.I,
        ),
    ),
    (
        "Secreto M&A / credenciales",
        re.compile(r"\b(api[_-]?key|contrase[nñ]a|password|token\s+secreto|oferta\s+confidencial\s+m&a)\b", re.I),
    ),
    ("Correo o teléfono personal identificable", re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")),
]

# Patrones de riesgo AMBAR (requieren anonimización o entorno corporativo autorizado)
AMBER_RULES: list[tuple[str, re.Pattern[str]]] = [
    (
        "Referencia interna con identificador o contrato",
        re.compile(
            r"\b(cliente\s+#?\d+|id_[a-z]+\s*[:=]?\s*\d+|contrato\s+#?\d+|factura\s+fac-\d+|"
            r"margen\s+interno\s+por\s+cliente|borrador\s+comercial\s+interno|empleado\s+#?\d+)\b",
            re.I,
        ),
    ),
    (
        "Contexto interno de negocio no público",
        re.compile(r"\b(uso\s+interno|minuta\s+de\s+reuni[oó]n|pol[ií]tica\s+interna|pendiente\s+de\s+anonimizar)\b", re.I),
    ),
]


@dataclass(frozen=True)
class PrivacyDecision:
    label: str
    reasons: list[str]


def classify_privacy_traffic_light(text: str) -> PrivacyDecision:
    """Clasifica un texto o prompt en VERDE, AMBAR o ROJO antes de usar un asistente de IA."""
    red_hits = [name for name, pat in RED_RULES if pat.search(text)]
    if red_hits:
        return PrivacyDecision(label="ROJO", reasons=red_hits)

    amber_hits = [name for name, pat in AMBER_RULES if pat.search(text)]
    if amber_hits:
        return PrivacyDecision(label="AMBAR", reasons=amber_hits)

    return PrivacyDecision(label="VERDE", reasons=["Sin PII ni datos internos restringidos detectados."])


def evaluate_privacy_cases(cases_path: str | Path) -> dict[str, Any]:
    """Evalúa el clasificador frente a los casos sintéticos etiquetados del Laboratorio 1."""
    rows = [json.loads(line) for line in Path(cases_path).read_text(encoding="utf-8").splitlines() if line.strip()]
    labels = ("VERDE", "AMBAR", "ROJO")
    confusion = {exp: {pred: 0 for pred in labels} for exp in labels}

    correct = 0
    errors: list[dict[str, Any]] = []
    for row in rows:
        dec = classify_privacy_traffic_light(row["prompt_text"])
        exp = row["expected_level"]
        confusion[exp][dec.label] += 1
        if dec.label == exp:
            correct += 1
        else:
            errors.append(
                {
                    "case_id": row["case_id"],
                    "expected": exp,
                    "predicted": dec.label,
                    "reasons": dec.reasons,
                }
            )

    red_total = sum(confusion["ROJO"].values())
    red_caught = confusion["ROJO"]["ROJO"]
    return {
        "n_cases": len(rows),
        "accuracy": round(correct / len(rows), 4) if rows else 0.0,
        "correct_count": correct,
        "red_recall": round(red_caught / red_total, 4) if red_total else 0.0,
        "red_missed_count": red_total - red_caught,
        "confusion": confusion,
        "errors": errors,
    }
