"""Laboratorio 3: Auditoría tabular celda-a-celda vs. resumen ingenuo de hoja de cálculo."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

import pandas as pd

EUR_STR_RE = re.compile(r"^-?\s*\d{1,3}(?:\.\d{3})*(?:,\d{1,2})?\s*€?$")


def parse_european_amount(value: Any) -> float | None:
    """Convierte importes numéricos o cadenas europeas ('1.250,50 €') a float."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    raw = str(value).strip().replace("€", "").replace(" ", "")
    if not raw or raw.lower() in ("nan", "none", "null"):
        return None
    if "," in raw and "." in raw:
        raw = raw.replace(".", "").replace(",", ".")
    elif "," in raw:
        raw = raw.replace(",", ".")
    try:
        return float(raw)
    except ValueError:
        return None


def audit_sales_table(csv_path: str | Path) -> dict[str, Any]:
    """Compara un resumen numérico ingenuo frente a una auditoría trazada celda a celda."""
    df = pd.read_csv(csv_path, dtype=str)
    n_rows_raw = int(len(df))

    # --- Cálculo ingenuo típico (cast directo to_numeric, sin deduplicar, ignorando formatos € ni abonos) ---
    naive_rev = pd.to_numeric(df["importe_eur"], errors="coerce")
    naive_cost = pd.to_numeric(df["coste_eur"], errors="coerce")
    unparsed_eu_strings = int(df["importe_eur"].notna().sum() - naive_rev.notna().sum())

    naive_net_revenue = float(naive_rev.fillna(0.0).sum())
    naive_valid_mask = naive_rev.notna() & naive_cost.notna()
    naive_margin_pct = (
        float((naive_rev[naive_valid_mask].sum() - naive_cost[naive_valid_mask].sum()) / naive_rev[naive_valid_mask].sum() * 100.0)
        if naive_rev[naive_valid_mask].sum() != 0
        else 0.0
    )

    # --- Auditoría celda a celda ---
    work = df.copy()
    work["rev_clean"] = work["importe_eur"].apply(parse_european_amount)
    work["cost_clean"] = work["coste_eur"].apply(parse_european_amount)

    duplicate_mask = work.duplicated(subset=["id_factura"], keep="first")
    n_duplicates = int(duplicate_mask.sum())
    dup_ids = work.loc[duplicate_mask, "id_factura"].tolist()

    dedup = work.loc[~duplicate_mask].copy()
    n_credit_notes = int((dedup["rev_clean"].fillna(0.0) < 0).sum())
    n_missing_costs = int(dedup["cost_clean"].isna().sum())
    n_mixed_slash_dates = int(dedup["fecha"].astype(str).str.contains("/", regex=False).sum())

    gross_sales_eur = float(dedup.loc[dedup["rev_clean"].fillna(0.0) > 0, "rev_clean"].sum())
    credit_notes_eur = float(dedup.loc[dedup["rev_clean"].fillna(0.0) < 0, "rev_clean"].sum())
    audited_net_revenue = float(dedup["rev_clean"].fillna(0.0).sum())

    complete_cost_mask = dedup["rev_clean"].notna() & dedup["cost_clean"].notna()
    audited_complete_rev = float(dedup.loc[complete_cost_mask, "rev_clean"].sum())
    audited_complete_cost = float(dedup.loc[complete_cost_mask, "cost_clean"].sum())
    audited_margin_pct = (
        float((audited_complete_rev - audited_complete_cost) / audited_complete_rev * 100.0)
        if audited_complete_rev != 0
        else 0.0
    )

    revenue_error_eur = naive_net_revenue - audited_net_revenue
    revenue_error_pct = (
        abs(revenue_error_eur) / abs(audited_net_revenue) * 100.0 if audited_net_revenue != 0 else 0.0
    )

    return {
        "dataset": Path(csv_path).name,
        "raw_rows": n_rows_raw,
        "audited_unique_invoices": int(len(dedup)),
        "traps_detected": {
            "duplicate_invoices": n_duplicates,
            "duplicate_ids_sample": dup_ids[:5],
            "unparsed_european_currency_strings": unparsed_eu_strings,
            "negative_credit_notes": n_credit_notes,
            "missing_cost_rows": n_missing_costs,
            "slash_date_format_rows": n_mixed_slash_dates,
        },
        "naive_summary": {
            "net_revenue_eur": round(naive_net_revenue, 2),
            "margin_pct_on_parsed_rows": round(naive_margin_pct, 2),
        },
        "audited_summary": {
            "gross_sales_eur": round(gross_sales_eur, 2),
            "credit_notes_eur": round(credit_notes_eur, 2),
            "net_revenue_eur": round(audited_net_revenue, 2),
            "margin_pct_on_complete_cost_rows": round(audited_margin_pct, 2),
        },
        "distortion": {
            "naive_minus_audited_eur": round(revenue_error_eur, 2),
            "abs_revenue_distortion_pct": round(revenue_error_pct, 2),
            "margin_diff_pp": round(naive_margin_pct - audited_margin_pct, 2),
        },
    }
