"""Pruebas unitarias para la auditoría tabular celda a celda (Laboratorio 3)."""

from __future__ import annotations

from pathlib import Path

import pytest

from biz_ai_lab.tabular_audit import audit_sales_table, parse_european_amount

ROOT = Path(__file__).resolve().parents[1]


def test_parse_european_currency_strings() -> None:
    assert parse_european_amount("1.250,50 €") == pytest.approx(1250.50)
    assert parse_european_amount("-340,25 €") == pytest.approx(-340.25)
    assert parse_european_amount("") is None


def test_tabular_audit_detects_all_injected_traps() -> None:
    res = audit_sales_table(ROOT / "data" / "sme_sales_q1_q4_synthetic.csv")
    assert res["raw_rows"] == 480
    assert res["audited_unique_invoices"] == 468
    traps = res["traps_detected"]
    assert traps["duplicate_invoices"] == 12
    assert traps["unparsed_european_currency_strings"] == 15
    assert traps["negative_credit_notes"] == 18
    assert traps["missing_cost_rows"] == 10
    assert abs(res["distortion"]["naive_minus_audited_eur"]) > 1000.0
