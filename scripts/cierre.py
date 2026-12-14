"""Facilitate a synthetic business close. Alejandro Montejo de Luna."""
import csv
from decimal import Decimal
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PLAN = [
    dict(label="Privacidad", owner="Facilitación", task="Clasificar y reescribir una petición",
         evidence="Decisión y fragmento que justifica retener o transformar la entrada",
         minutes=[15, 75, 30]),
    dict(label="Verificación", owner="Responsable del proceso", task="Comprobar el importe y su condición",
         evidence="Respuesta, cita, identificador y una pregunta sin respuesta",
         minutes=[20, 80, 20]),
    dict(label="Cierre", owner="Revisión de datos", task="Conciliar el CSV y defender el resultado",
         evidence="Puente de importes con filas, límites y responsable del seguimiento",
         minutes=[15, 80, 25]),
]


def amount(s):
    """Exact cents for the two formats in the supplied export."""
    raw = s.strip()
    if re.fullmatch(r"-?\d+(?:\.\d{1,2})?", raw):
        return int(Decimal(raw) * 100), False
    if re.fullmatch(r"-?(?:\d{1,3}(?:\.\d{3})+|\d+),\d{2}\s*€", raw):
        number = raw.removesuffix("€").strip().replace(".", "").replace(",", ".")
        return int(Decimal(number) * 100), True
    raise ValueError(f"Importe fuera de formato: {s!r}")


def reconcile(rows):
    seen = {}
    raw = audited = 0
    events = dict(format=[], duplicate=[], credit=[], missing=[])
    for line, row in enumerate(rows, start=2):
        key = row["id_factura"].strip()
        if not key:
            raise ValueError("Factura sin identificador")
        cents, localized = amount(row["importe_eur"])
        record = dict(line=line, id=key, text=row["importe_eur"], cents=cents)
        if localized:
            events["format"].append(record)
        else:
            raw += cents
        if key in seen:
            first, orig = seen[key]
            if orig != row:
                raise ValueError(f"Conflicto entre las líneas {first} y {line}")
            events["duplicate"].append(dict(record, first=first))
            continue
        seen[key] = (line, row)
        audited += cents
        if cents < 0:
            events["credit"].append(record)
        if not row["coste_eur"].strip():
            events["missing"].append(record)
    totals = {k: sum(x["cents"] for x in group) for k, group in events.items()}
    if not seen or raw + totals["format"] - totals["duplicate"] != audited:
        raise ValueError("No se puede conciliar este lote")
    return dict(raw=raw, audited=audited, totals=totals, events=events, unique=len(seen),
                count=len(seen) + len(events["duplicate"]))


def pick(filename, field, keys):
    rows = (ROOT / "data" / filename).read_text(encoding="utf-8").splitlines()
    by_id = {r[field]: r for r in map(json.loads, rows)}
    return [by_id[key] for key in keys]


def data():
    with (ROOT / "data/sme_sales_q1_q4_synthetic.csv").open(encoding="utf-8", newline="") as f:
        ledger = reconcile(csv.DictReader(f))
    privacy = pick("sme_privacy_cases.jsonl", "case_id", ["PRIV-11", "PRIV-28", "PRIV-01"])
    drafts = pick("sme_llm_drafts_to_audit.jsonl", "draft_id", ["AUD-16", "AUD-02", "AUD-11", "AUD-26"])
    corpus = json.loads((ROOT / "data/sme_policy_corpus.json").read_text(encoding="utf-8"))
    clause = next(x for x in corpus if x["clause_id"] == "POL-01.1")
    return dict(plan=PLAN, ledger=ledger, privacy=privacy, drafts=drafts, clause=clause)


def render(payload):
    template = (ROOT / "scripts/cierre.html").read_text(encoding="utf-8")
    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    return template.replace("__DATA__", blob)


if __name__ == "__main__":
    payload = data()
    f = ROOT / "docs/index.html"
    f.parent.mkdir(exist_ok=True)
    f.write_text(render(payload), encoding="utf-8", newline="\n")
    a = payload["ledger"]
    print("Minutes:", sum(sum(p["minutes"]) for p in PLAN))
    print("Guided practice:", sum(p["minutes"][1] for p in PLAN))
    print("Rows / unique:", a["count"], a["unique"])
    print("Cents:", a["raw"], a["totals"], a["audited"])
    print("Events:", {k: len(v) for k, v in a["events"].items()})
