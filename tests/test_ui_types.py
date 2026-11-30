"""Runs app.py against a stand-in for Streamlit that enforces its slider type rules, for every page and dataset."""
import os, sys, types, runpy, unittest
ROOT = os.path.join(os.path.dirname(__file__), ".."); sys.path.insert(0, ROOT)
from core import data as D, workflow as W

class Ctx:
    def __init__(s, st): s.st = st
    def __enter__(s): return s
    def __exit__(s, *a): return False
    def __getattr__(s, n): return getattr(s.st, n)

def make_st(state, page):
    st = types.ModuleType("streamlit"); st.session_state = state; calls = []
    def slider(label, min_value=None, max_value=None, value=None, step=None, **k):
        vals = [x for x in (min_value, max_value, value, step) if x is not None]
        assert len({type(x) for x in vals}) == 1, f"slider '{label}' mixes types: {[type(x).__name__ for x in vals]}"
        assert min_value <= value <= max_value, f"slider '{label}' value out of range"; calls.append(label); return value
    st.slider = slider
    st.columns = lambda spec: [Ctx(st) for _ in range(spec if isinstance(spec, int) else len(spec))]
    st.pick = 0; st.selectbox = lambda label, options, **k: list(options)[st.pick % len(list(options))]
    st.radio = lambda *a, **k: page
    st.button = st.form_submit_button = lambda *a, **k: False
    st.file_uploader = lambda *a, **k: None; st.text_input = lambda *a, **k: ""
    st.container = st.form = lambda *a, **k: Ctx(st); st.sidebar = Ctx(st)
    st.cache_data = lambda **k: (lambda f: f); st.__getattr__ = lambda n: (lambda *a, **k: None)
    st.set_page_config = lambda **k: None; st.calls = calls; return st

class Any:
    def __init__(s, *a, **k): pass
    def __getattr__(s, n): return lambda *a, **k: s

def run(state, page, pick=0):
    st = make_st(state, page); st.pick = pick; go = types.ModuleType("plotly.graph_objects"); go.__getattr__ = lambda n: Any
    pl = types.ModuleType("plotly"); pl.graph_objects = go
    old = {k: sys.modules.get(k) for k in ("streamlit", "plotly", "plotly.graph_objects")}
    sys.modules.update({"streamlit": st, "plotly": pl, "plotly.graph_objects": go})
    try: runpy.run_path(os.path.join(ROOT, "app.py"))
    finally:
        for k, v in old.items(): sys.modules.pop(k, None) if v is None else sys.modules.__setitem__(k, v)
    return st.calls

class T(unittest.TestCase):
    def test_all_pages_demo_and_uploaded(self):
        for ds_name in ("demo", "uploaded"):
            S = {}
            if ds_name == "uploaded":
                h, m, meta, info = D.build(D.parse(D.template_csv())); W.fresh(S, dict(hist=h, models=m, meta=meta, info=info))
            run(S, "Command Center"); W.generate(S, "balanced", .15, .15)
            for page in ("Simulation Studio", "Pricing Workflow", "Market Agent", "Data Upload", "Audit Trail", "Command Center"):
                calls = run(S, page)
                if page == "Simulation Studio": self.assertGreaterEqual(len(calls), 7)
    def test_every_product_slider_types(self):
        S = {}; run(S, "Command Center")
        for sku in S["ds"]["meta"]:
            S["ds"]["meta"][sku]["list"] = int(S["ds"]["meta"][sku]["list"]); S["prices"][sku] = int(S["prices"][sku])
        for i in range(8): run(S, "Simulation Studio", i)
if __name__ == "__main__": unittest.main()
