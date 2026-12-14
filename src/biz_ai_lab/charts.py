"""Gráfico resumen de 3 paneles para el taller práctico de IA aplicada a empresas."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def render_workshop_chart(benchmark: dict[str, Any], output_path: str | Path) -> Path:
    """Genera 3 paneles limpios sobre fondo blanco legible en móvil."""
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.9,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(16.0, 5.5), dpi=200, facecolor="#ffffff")
    fig.subplots_adjust(top=0.77, bottom=0.19, left=0.055, right=0.975, wspace=0.31)

    fig.suptitle(
        "Taller de IA Aplicada a Empresas: 3 controles antes de llevar la IA al negocio",
        fontsize=14.5,
        fontweight="bold",
        color="#0f172a",
        y=0.95,
    )
    fig.text(
        0.5,
        0.885,
        "100 % datos sintéticos de PYME · Lab 1 Semáforo privacidad (n=30) · Lab 2 Auditor de citas/cifras (n=30) · Lab 3 Auditoría tabular (480 filas)",
        ha="center",
        fontsize=9.6,
        color="#475569",
    )

    # --- Panel A: Lab 1 Privacidad ---
    ax = axes[0]
    ax.set_facecolor("#ffffff")
    priv = benchmark["lab1_privacy"]
    vals_a = [round(100.0 * priv["accuracy"], 2), round(100.0 * priv["red_recall"], 2)]
    labels_a = ["Exactitud global\n(VERDE/ÁMBAR/ROJO)", "Detección de riesgo\nROJO (PII/Secretos)"]
    bars_a = ax.bar(labels_a, vals_a, color=["#0284c7", "#059669"], width=0.52, edgecolor="#1e293b", linewidth=0.6)
    ax.set_ylim(0, 118)
    ax.set_ylabel("Porcentaje (%)", fontsize=9.5, color="#1e293b")
    ax.set_title("A. Lab 1 · Semáforo de privacidad", fontsize=11, fontweight="bold", color="#0f172a", pad=10)
    ax.grid(axis="y", linestyle="--", alpha=0.35, color="#94a3b8")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=8.7)
    for bar, v in zip(bars_a, vals_a):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            v + 2.5,
            f"{v:.1f}%",
            ha="center",
            va="bottom",
            fontsize=9.4,
            fontweight="bold",
            color="#0f172a",
        )

    # --- Panel B: Lab 2 Auditor de citas/cifras/polaridad ---
    ax = axes[1]
    ax.set_facecolor("#ffffff")
    aud = benchmark["lab2_citation_auditor"]["auditors"]
    keys = ["lexical_overlap_baseline", "clause_id_existence_only", "full_deterministic_auditor"]
    labels_b = ["Solapamiento\nléxico", "Solo ID\ncláusula", "Auditor\ncompleto"]
    recalls = [round(100.0 * aud[k]["recall"], 2) for k in keys]
    f1s = [round(100.0 * aud[k]["f1"], 2) for k in keys]

    xb = np.arange(len(keys))
    w = 0.31
    b1 = ax.bar(xb - 0.18, recalls, width=w, color="#0284c7", label="Recall trampas (%)", edgecolor="#1e293b", linewidth=0.6)
    b2 = ax.bar(xb + 0.18, f1s, width=w, color="#059669", label="F1-score (%)", edgecolor="#1e293b", linewidth=0.6)
    ax.set_xticks(xb)
    ax.set_xticklabels(labels_b, fontsize=8.6)
    ax.set_ylim(0, 126)
    ax.set_ylabel("Porcentaje (%)", fontsize=9.3, color="#1e293b")
    ax.set_title("B. Lab 2 · Detección de alucinaciones sutiles", fontsize=10.8, fontweight="bold", color="#0f172a", pad=10)
    ax.grid(axis="y", linestyle="--", alpha=0.35, color="#94a3b8")
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=8.2, loc="upper left")
    for bars in (b1, b2):
        for bar in bars:
            v = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                v + 2.2,
                f"{v:.1f}%",
                ha="center",
                va="bottom",
                fontsize=7.8,
                fontweight="bold",
                color="#0f172a",
            )

    # --- Panel C: Lab 3 Auditoría tabular ---
    ax = axes[2]
    ax.set_facecolor("#ffffff")
    tab = benchmark["lab3_tabular_audit"]
    rev_naive_k = tab["naive_summary"]["net_revenue_eur"] / 1000.0
    rev_aud_k = tab["audited_summary"]["net_revenue_eur"] / 1000.0
    labels_c = ["Resumen ingenuo\n(sin auditar)", "Auditoría\ncelda-a-celda"]
    vals_c = [rev_naive_k, rev_aud_k]
    bars_c = ax.bar(labels_c, vals_c, color=["#dc2626", "#059669"], width=0.52, edgecolor="#1e293b", linewidth=0.6)
    top_c = max(vals_c) * 1.28 if max(vals_c) > 0 else 100.0
    ax.set_ylim(0, top_c)
    ax.set_ylabel("Ingreso neto reportado (miles EUR)", fontsize=9.3, color="#1e293b")
    ax.set_title("C. Lab 3 · Trazabilidad tabular (480 filas)", fontsize=10.6, fontweight="bold", color="#0f172a", pad=10)
    dist_eur = tab["distortion"]["naive_minus_audited_eur"]
    ax.text(
        0.5,
        0.92,
        f"Error neto: {dist_eur:+,.0f} € (15 '€' omitidos, 12 dup., 18 abonos)",
        transform=ax.transAxes,
        ha="center",
        va="top",
        fontsize=7.9,
        color="#475569",
    )
    ax.grid(axis="y", linestyle="--", alpha=0.35, color="#94a3b8")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=8.7)
    for bar, v in zip(bars_c, vals_c):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            v + top_c * 0.025,
            f"{v:,.1f} k€",
            ha="center",
            va="bottom",
            fontsize=9.2,
            fontweight="bold",
            color="#0f172a",
        )

    fig.text(
        0.5,
        0.025,
        "Todos los casos, borradores, políticas y ventas son 100 % sintéticos (seed=2026) · Ejecución offline CPU sin GPU · Alejandro Montejo de Luna",
        ha="center",
        fontsize=8.5,
        color="#64748b",
    )

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200, facecolor="#ffffff")
    plt.close(fig)
    return out
