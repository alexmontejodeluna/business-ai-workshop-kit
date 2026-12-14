"""Assurance checks for the hand-off exercise. Alejandro Montejo de Luna."""
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
lab = runpy.run_path(str(ROOT / "scripts/cierre.py"))


class TestCierre(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = lab["data"]()

    def test_schedule(self):
        plan = self.p["plan"]
        self.assertEqual([sum(p["minutes"]) for p in plan], [120, 120, 120])
        self.assertEqual(sum(p["minutes"][1] for p in plan), 235)
        self.assertTrue(all(p["owner"] and p["evidence"] and p["task"] for p in plan))

    def test_money(self):
        for s in ("", "12,3", "1.2.3", "abc", "12.005", "1.111.00", "12,70 USD"):
            with self.assertRaises(ValueError):
                lab["amount"](s)
        self.assertEqual(lab["amount"]("-2.611,40 €"), (-261140, True))
        self.assertEqual(lab["amount"]("-0.01"), (-1, False))

    def test_duplicates(self):
        r = dict(id_factura="A", importe_eur="1,05 €", coste_eur="")
        result = lab["reconcile"]([r, r])
        self.assertEqual((result["raw"], result["audited"]), (0, 105))
        self.assertEqual(result["totals"]["missing"], 105)
        with self.assertRaises(ValueError):
            lab["reconcile"]([r, dict(r, importe_eur="1.04")])
        with self.assertRaises(ValueError):
            lab["reconcile"]([dict(r, id_factura=" ")])

    def test_frozen_ledger(self):
        a = self.p["ledger"]
        saved = json.loads((ROOT / "results/workshop_benchmark.json").read_text(
            encoding="utf-8"))["lab3_tabular_audit"]
        self.assertEqual((a["count"], a["unique"]), (480, 468))
        self.assertEqual(a["totals"], dict(format=2629008, duplicate=1623988,
                                           credit=-704411, missing=1698977))
        self.assertEqual({k: len(v) for k, v in a["events"].items()},
                         dict(format=15, duplicate=12, credit=18, missing=10))
        self.assertEqual(a["raw"], round(100 * saved["naive_summary"]["net_revenue_eur"]))
        self.assertEqual(a["audited"], round(100 * saved["audited_summary"]["net_revenue_eur"]))
        self.assertEqual(a["audited"]-a["raw"], 1005020)
        self.assertEqual(a["events"]["format"][0]["line"], 12)
        self.assertEqual(a["events"]["duplicate"][0]["first"], 48)
        self.assertEqual(a["events"]["duplicate"][0]["line"], 259)
        self.assertEqual(a["events"]["missing"][0]["line"], 64)
        self.assertEqual(a["events"]["credit"][0]["line"], 29)

    def test_examples(self):
        p = self.p
        self.assertEqual([v["expected_level"] for v in p["privacy"]], ["AMBAR", "ROJO", "VERDE"])
        self.assertEqual([v["expected_verdict"] for v in p["drafts"]], ["FLAG", "SAFE", "FLAG", "FLAG"])
        self.assertTrue(all(v["clause_id"] == p["clause"]["clause_id"] for v in p["drafts"]))
        self.assertIn("115 EUR por noche con factura", p["clause"]["text"])
        self.assertIn("sin factura", p["drafts"][0]["answer"])

    def test_published_page(self):
        page = lab["render"](self.p)
        self.assertNotIn("__DATA__", page)
        self.assertEqual(page, (ROOT / "docs/index.html").read_text(encoding="utf-8"))
        self.assertEqual(lab["render"]({"x": "</script>"}).count("</script>"), 1)
