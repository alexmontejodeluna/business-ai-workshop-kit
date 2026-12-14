"""CLI reproducible para los tres laboratorios del taller de IA aplicada a empresas."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .charts import render_workshop_chart
from .citations import evaluate_citation_auditors
from .privacy import evaluate_privacy_cases
from .tabular_audit import audit_sales_table


def build_workshop_summary(data_dir: str | Path, results_dir: str | Path, chart_path: str | Path) -> dict:
    ddir = Path(data_dir)
    rdir = Path(results_dir)
    priv = evaluate_privacy_cases(ddir / "sme_privacy_cases.jsonl")
    cit = evaluate_citation_auditors(ddir / "sme_policy_corpus.json", ddir / "sme_llm_drafts_to_audit.jsonl")
    tab = audit_sales_table(ddir / "sme_sales_q1_q4_synthetic.csv")

    summary = {
        "dataset_notice": "100% synthetic SME scenarios, policy drafts, and invoice ledger (zero real clients/students).",
        "lab1_privacy": priv,
        "lab2_citation_auditor": cit,
        "lab3_tabular_audit": tab,
    }
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "workshop_benchmark.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    render_workshop_chart(summary, chart_path)
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="biz-ai-lab")
    sub = parser.add_subparsers(dest="command", required=True)

    p_sum = sub.add_parser("build-summary", help="Reconstruye results/workshop_benchmark.json y gráfico.")
    p_sum.add_argument("--data-dir", default="data")
    p_sum.add_argument("--results-dir", default="results")
    p_sum.add_argument("--chart", default="assets/business_ai_workshop_overview.png")

    p_tab = sub.add_parser("audit-tabular", help="Ejecuta Laboratorio 3 sobre el CSV tabular.")
    p_tab.add_argument("--csv", default="data/sme_sales_q1_q4_synthetic.csv")

    p_ver = sub.add_parser("verify-saved", help="Verifica que workshop_benchmark.json coincide exactamente.")
    p_ver.add_argument("--data-dir", default="data")
    p_ver.add_argument("--results-dir", default="results")

    args = parser.parse_args(argv)

    if args.command == "build-summary":
        summary = build_workshop_summary(args.data_dir, args.results_dir, args.chart)
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    if args.command == "audit-tabular":
        res = audit_sales_table(args.csv)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.command == "verify-saved":
        ddir = Path(args.data_dir)
        rdir = Path(args.results_dir)
        saved = json.loads((rdir / "workshop_benchmark.json").read_text(encoding="utf-8"))
        fresh_priv = evaluate_privacy_cases(ddir / "sme_privacy_cases.jsonl")
        fresh_cit = evaluate_citation_auditors(ddir / "sme_policy_corpus.json", ddir / "sme_llm_drafts_to_audit.jsonl")
        fresh_tab = audit_sales_table(ddir / "sme_sales_q1_q4_synthetic.csv")
        if (
            fresh_priv != saved["lab1_privacy"]
            or fresh_cit != saved["lab2_citation_auditor"]
            or fresh_tab != saved["lab3_tabular_audit"]
        ):
            print("Mismatch between raw fixtures and saved workshop_benchmark.json!", file=sys.stderr)
            return 1
        print("OK: saved workshop_benchmark.json reproduces exactly.")
        return 0

    return 2


if __name__ == "__main__":
    sys.exit(main())
