"""Pruebas para el auditor determinista de citas y reproducibilidad del benchmark."""

from __future__ import annotations

import json
from pathlib import Path

from biz_ai_lab.citations import GroundedAnswer, evaluate_citation_auditors, verify_grounded_citation
from biz_ai_lab.cli import main as cli_main

ROOT = Path(__file__).resolve().parents[1]


def test_citation_verifier_catches_fake_clause_numbers_and_polarity() -> None:
    cmap = {"POL-01.1": "El límite de dieta es de 48 EUR diarios y hotel de 115 EUR con factura nominativa."}
    bad_clause = GroundedAnswer(status="RESPUESTA", clause_id="POL-99.9", quote="48 EUR", answer="Son 48 EUR.")
    assert verify_grounded_citation(bad_clause, cmap)[0] is False

    bad_num = GroundedAnswer(
        status="RESPUESTA",
        clause_id="POL-01.1",
        quote="límite de dieta es de 48 EUR diarios",
        answer="El límite es de 95 EUR al día.",
    )
    ok_num, reasons_num = verify_grounded_citation(bad_num, cmap)
    assert ok_num is False and any("95" in r for r in reasons_num)

    bad_pol = GroundedAnswer(
        status="RESPUESTA",
        clause_id="POL-01.1",
        quote="hotel de 115 EUR con factura nominativa",
        answer="Se reembolsan hasta 115 EUR de hotel sin factura nominativa.",
    )
    ok_pol, reasons_pol = verify_grounded_citation(bad_pol, cmap)
    assert ok_pol is False and any("inversión" in r.lower() for r in reasons_pol)

    good = GroundedAnswer(
        status="RESPUESTA",
        clause_id="POL-01.1",
        quote="límite de dieta es de 48 EUR diarios",
        answer="El límite reembolsable es de 48 EUR diarios con factura nominativa.",
    )
    assert verify_grounded_citation(good, cmap) == (True, [])


def test_full_auditor_catches_all_traps_with_zero_false_positives() -> None:
    res = evaluate_citation_auditors(
        ROOT / "data" / "sme_policy_corpus.json",
        ROOT / "data" / "sme_llm_drafts_to_audit.jsonl",
    )
    assert res["n_drafts"] == 30
    full = res["auditors"]["full_deterministic_auditor"]
    lex = res["auditors"]["lexical_overlap_baseline"]
    assert full["recall"] == 1.0
    assert full["false_positive_rate"] == 0.0
    assert full["f1"] == 1.0
    assert lex["recall"] < full["recall"]


def test_saved_workshop_benchmark_reproduces_when_present() -> None:
    bm_path = ROOT / "results" / "workshop_benchmark.json"
    if not bm_path.exists():
        return
    data = json.loads(bm_path.read_text(encoding="utf-8"))
    assert data["lab1_privacy"]["n_cases"] == 30
    assert data["lab2_citation_auditor"]["n_drafts"] == 30
    assert data["lab3_tabular_audit"]["raw_rows"] == 480
    assert cli_main(["verify-saved", "--data-dir", str(ROOT / "data"), "--results-dir", str(ROOT / "results")]) == 0
