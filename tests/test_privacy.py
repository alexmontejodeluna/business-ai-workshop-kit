"""Pruebas unitarias para el semáforo de privacidad (Laboratorio 1)."""

from __future__ import annotations

from pathlib import Path

from biz_ai_lab.privacy import classify_privacy_traffic_light, evaluate_privacy_cases

ROOT = Path(__file__).resolve().parents[1]


def test_privacy_catches_synthetic_pii_as_red() -> None:
    d_iban = classify_privacy_traffic_light("Pagar al IBAN ES91 2100 0418 4502 0005 1332 mañana.")
    assert d_iban.label == "ROJO"

    d_dni = classify_privacy_traffic_light("Alta de empleado con DNI 12345678Z.")
    assert d_dni.label == "ROJO"

    d_green = classify_privacy_traffic_light("Resume recomendaciones públicas de prevención laboral.")
    assert d_green.label == "VERDE"


def test_privacy_fixture_has_100pct_red_recall() -> None:
    res = evaluate_privacy_cases(ROOT / "data" / "sme_privacy_cases.jsonl")
    assert res["n_cases"] == 30
    assert res["red_recall"] == 1.0
    assert res["red_missed_count"] == 0
    assert res["accuracy"] >= 0.9
