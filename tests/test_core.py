import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from core import data as D, workflow as W, engine as E

def state():
    h, m, meta, info = D.restore_demo(); S = {}; W.fresh(S, dict(hist=h, models=m, meta=meta, info=info)); return S

class T(unittest.TestCase):
    def test_sessions_are_isolated(self):
        A = state(); B = state(); p = D.parse(D.template_csv()); h, m, meta, info = D.build(p); W.fresh(B, dict(hist=h, models=m, meta=meta, info=info))
        self.assertEqual(len(A["ds"]["meta"]), 8); self.assertEqual(len(B["ds"]["meta"]), 3); self.assertEqual(len(E.META), 8)
    def test_workflow(self):
        S = state(); self.assertGreater(W.generate(S, "balanced", .15, .15), 0); big = [r for r in S["recs"] if r["needs_manager"]]
        if big: self.assertIn("error", W.decide(S, big[0]["id"], "approve", "a", "analyst"))
        r = S["recs"][0]; self.assertTrue(W.decide(S, r["id"], "approve", "m", "manager").get("ok")); self.assertEqual(S["prices"][r["sku"]], r["new"])
        self.assertEqual(W.advance(S, seed=1), 1); self.assertTrue(any(a["Event"] == "price_changed" for a in S["audit"]))
    def test_overview_and_agent(self):
        S = state(); ov = W.overview(S["ds"], S["prices"]); self.assertEqual(len(ov["items"]), 8)
        self.assertIn("answer", E.ask("why is Aero losing share", S["ds"]["hist"], S["ds"]["models"], S["prices"], S["ds"]["meta"]))
    def test_validation(self):
        self.assertTrue(D.parse("date,sku\n2024-01-01,A")["errors"])
if __name__ == "__main__": unittest.main()
