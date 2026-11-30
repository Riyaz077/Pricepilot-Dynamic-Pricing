"""CSV ingestion: validation, preview, model training, template. Supports 1-8 competitors."""
import csv, io, os, re, statistics, datetime as dt, copy
from . import engine as E

ALIAS = {"price": "our_price", "cost": "unit_cost", "units": "units_sold", "product": "product_name", "name": "product_name", "inventory": "stock"}
REQUIRED = ["date", "sku", "our_price", "unit_cost", "units_sold"]
MIN_DAYS = 20

def cname(c):
    n = re.sub(r"_?price$", "", c); n = re.sub(r"^competitor_?|^comp_?", "", n).strip("_ ")
    return f"Competitor {n}" if n.isdigit() else (n.replace("_", " ").title() or c)

def pdate(x):
    for f in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d", "%m/%d/%Y"):
        try: return dt.datetime.strptime(x.strip(), f).date()
        except ValueError: pass
    raise ValueError("bad date")

def num(x): return float(re.sub(r"[,$₹€£\s]", "", x))

def parse(text):
    out = dict(errors=[], warnings=[], rows=[], comps=[], headers=[], preview=[])
    rd = csv.reader(io.StringIO(text.lstrip("\ufeff")))
    try: head = next(rd)
    except StopIteration: out["errors"].append("File is empty."); return out
    cols = [ALIAS.get(c, c) for c in (h.strip().lower().replace(" ", "_") for h in head)]; out["headers"] = head
    miss = [c for c in REQUIRED if c not in cols]
    if miss: out["errors"].append("Missing required column(s): " + ", ".join(miss))
    ci = {i: cname(c) for i, c in enumerate(cols) if c.startswith("comp")}
    if not ci: out["errors"].append("Need at least one competitor price column (e.g. comp_nova_price).")
    if len(ci) > 8: out["errors"].append("A maximum of 8 competitors is supported.")
    if out["errors"]: return out
    out["comps"] = list(ci.values()); ix = {c: i for i, c in enumerate(cols)}; bad = []; rows = []
    for ln, r in enumerate(rd, 2):
        if not any(x.strip() for x in r): continue
        if len(out["preview"]) < 8: out["preview"].append(r)
        try:
            g = lambda c: r[ix[c]].strip() if c in ix and ix[c] < len(r) else ""
            row = dict(date=pdate(g("date")), sku=g("sku"), name=g("product_name") or g("sku"), cat=g("category") or "General",
                       price=num(g("our_price")), cost=num(g("unit_cost")), units=max(num(g("units_sold")), .5),
                       stock=num(g("stock")) if g("stock") else None,
                       comp={n: (num(r[i]) if i < len(r) and r[i].strip() else None) for i, n in ci.items()})
            if not row["sku"] or row["price"] <= 0 or row["cost"] < 0 or any(v is not None and v <= 0 for v in row["comp"].values()): raise ValueError("invalid value")
            rows.append(row)
        except (ValueError, IndexError):
            bad.append(ln)
    if bad: out["warnings"].append(f"{len(bad)} invalid row(s) skipped (e.g. line {', '.join(map(str, bad[:5]))}).")
    out["rows"] = rows
    by = {}
    for r in rows: by.setdefault(r["sku"], []).append(r)
    ok = {k: v for k, v in by.items() if len({x["date"] for x in v}) >= MIN_DAYS}
    for k in set(by) - set(ok): out["warnings"].append(f"{k}: skipped, needs at least {MIN_DAYS} distinct days of data.")
    if not ok: out["errors"].append(f"No product has {MIN_DAYS}+ days of valid history.")
    out["by"] = ok; return out

def summary(p):
    rows = [r for v in p.get("by", {}).values() for r in v]
    st = dict(rows=len(rows), products=len(p.get("by", {})), competitors=p["comps"],
              start=str(min(r["date"] for r in rows)) if rows else "-", end=str(max(r["date"] for r in rows)) if rows else "-")
    return dict(errors=p["errors"], warnings=p["warnings"], headers=p["headers"], preview=p["preview"], stats=st)

def build(p):
    meta, hist, warns, comps = {}, {}, list(p["warnings"]), p["comps"]
    for sku, v in p["by"].items():
        d = {}
        for r in sorted(v, key=lambda x: x["date"]): d[r["date"]] = r
        v = list(d.values()); last = {}; rows = []; hs = {c: [] for c in comps}
        for r in v:
            for c in comps:
                if r["comp"][c] is not None: last[c] = r["comp"][c]
            if len(last) < len(comps): continue
            promo = []
            for c in comps:
                h = hs[c][-7:]
                if len(h) >= 3 and last[c] < .92 * statistics.median(h): promo.append(c)
                hs[c].append(last[c])
            sh = dict(last); rows.append(dict(date=str(r["date"]), price=r["price"], comp=sh, promo=promo, cavg=sum(sh.values()) / len(sh), units=r["units"]))
        if len(rows) < MIN_DAYS: warns.append(f"{sku}: skipped (too few complete rows)."); continue
        a = v[-1]; avg14 = sum(x["units"] for x in rows[-14:]) / min(14, len(rows))
        meta[sku] = dict(sku=sku, name=a["name"], cat=a["cat"], cost=a["cost"], list=a["price"], base=avg14, stock=a["stock"] or round(avg14 * 45), true_e=-1.5)
        hist[sku] = rows
    models = {}
    for k, r in hist.items():
        models[k] = E.fit(r); meta[k]["true_e"] = models[k]["b"]
        if models[k].get("flag"): warns.append(f"{k}: {'low price variation' if models[k]['flag'] == 'low_price_variation' else 'unstable elasticity'}; estimate is low-confidence.")
        if meta[k]["cost"] >= meta[k]["list"]: warns.append(f"{k}: unit cost is not below price.")
    rws = [x for r in hist.values() for x in r]
    return hist, models, meta, dict(source="custom", products=len(hist), rows=len(rws), start=min(x["date"] for x in rws), end=max(x["date"] for x in rws), comps=comps, warnings=warns[:12])

def restore_demo():
    meta = copy.deepcopy(E.DEMO_META); comps = list(E.DEMO_COMPS)
    h = E.gen_history(meta=meta, comps=comps); m = {k: E.fit(v) for k, v in h.items()}
    return h, m, meta, dict(source="demo", products=len(h), rows=sum(len(v) for v in h.values()), start=h["SKU-100"][0]["date"], end=h["SKU-100"][-1]["date"], comps=comps, warnings=[])

def template_csv():
    meta = {k: E.DEMO_META[k] for k in list(E.DEMO_META)[:3]}; h = E.gen_history(meta=meta, comps=E.DEMO_COMPS)
    o = io.StringIO(); w = csv.writer(o)
    w.writerow(["date", "sku", "product_name", "category", "our_price", "unit_cost", "units_sold", "stock"] + [f"comp_{c.lower()}_price" for c in E.DEMO_COMPS])
    for k, rows in h.items():
        m = meta[k]
        for r in rows[-60:]: w.writerow([r["date"], k, m["name"], m["cat"], r["price"], m["cost"], r["units"], m["stock"]] + [r["comp"][c] for c in E.DEMO_COMPS])
    return o.getvalue()
