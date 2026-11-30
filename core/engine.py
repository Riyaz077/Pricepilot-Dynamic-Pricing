"""PricePilot engine: synthetic market data, elasticity model, optimizer, simulator, market agent."""
import math, random
from datetime import date, timedelta

COMPS = ["NovaMart", "PriceHive", "ZenCart"]
# sku, name, category, unit cost, list price, true elasticity, base units/day, stock
CATALOG = [
 ("SKU-100","Aero Wireless Earbuds","Audio",32,69,-2.1,60,2400),
 ("SKU-101","Pulse Smartwatch S2","Wearables",58,129,-1.6,35,1500),
 ("SKU-102","Volt 20K Power Bank","Accessories",14,39,-2.4,80,3200),
 ("SKU-103","Lumen 4K Webcam","Peripherals",41,89,-1.3,22,900),
 ("SKU-104","Forge Mechanical Keyboard","Peripherals",36,99,-1.1,28,1100),
 ("SKU-105","Orbit Bluetooth Speaker","Audio",27,59,-1.9,48,1800),
 ("SKU-106","Nimbus Laptop Stand","Accessories",9,29,-2.6,70,2600),
 ("SKU-107","Atlas Travel Router","Networking",30,79,-1.4,26,1000),
]
DAYS = 90
import copy
META = {c[0]: dict(sku=c[0], name=c[1], cat=c[2], cost=c[3], list=c[4], true_e=c[5], base=c[6], stock=c[7]) for c in CATALOG}

DEMO_META = copy.deepcopy(META)
DEMO_COMPS = list(COMPS)

def gen_history(seed=7, meta=None, comps=None):
    cs = comps or COMPS; rnd = random.Random(seed); start = date.today() - timedelta(days=DAYS); hist = {}
    for m in (meta or META).values():
        base = {c: m["list"] * rnd.uniform(.96, 1.06) for c in cs}; p = m["list"]; rows = []
        for d in range(DAYS):
            if d % 7 == 0: p = round(m["list"] * (1 + rnd.uniform(-.1, .1)), 2)
            shown, promo = {}, []
            for c in cs:
                base[c] = max(m["cost"] * 1.1, base[c] * (1 + rnd.gauss(0, .012)))
                on = rnd.random() < .05
                shown[c] = round(base[c] * (.85 if on else 1), 2)
                if on: promo.append(c)
            cavg = sum(shown.values()) / len(cs)
            season = 1 + .1 * math.sin(d / 7 * 2 * math.pi)
            u = m["base"] * (p / m["list"]) ** m["true_e"] * (cavg / p) ** .5 * season * math.exp(rnd.gauss(0, .06))
            rows.append(dict(date=str(start + timedelta(days=d)), price=p, comp=shown, promo=promo, cavg=cavg, units=max(1, round(u))))
        hist[m["sku"]] = rows
    return hist

def ols(X, y):
    n = len(X[0])
    A = [[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)]
    B = [sum(r[i] * t for r, t in zip(X, y)) for i in range(n)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[piv] = A[piv], A[i]; B[i], B[piv] = B[piv], B[i]
        for r in range(n):
            if r != i:
                f = A[r][i] / A[i][i]; A[r] = [x - f * z for x, z in zip(A[r], A[i])]; B[r] -= f * B[i]
    return [B[i] / A[i][i] for i in range(n)]

def fit(rows):
    ys = [math.log(max(r["units"], .5)) for r in rows]; lp = [math.log(r["price"]) for r in rows]; lc = [math.log(r["cavg"]) for r in rows]
    mean = lambda v: sum(v) / len(v); sd = math.sqrt(mean([(x - mean(lp)) ** 2 for x in lp])); flag = None
    def prior(b, c): return mean(ys) - b * mean(lp) - c * mean(lc)
    try:
        if sd < .01: raise ZeroDivisionError
        a, b, c = ols([[1, p, q] for p, q in zip(lp, lc)], ys)
        if not -6 <= b <= -.2 or not 0 <= c <= 2:
            b = min(max(b, -6), -.2); c = min(max(c, 0), 2); a = prior(b, c); flag = "unstable"
    except ZeroDivisionError:
        b, c = -1.5, .5; a = prior(b, c); flag = "low_price_variation"
    mu = mean(ys); res = sum((t - (a + b * p + c * q)) ** 2 for p, q, t in zip(lp, lc, ys)); tot = sum((t - mu) ** 2 for t in ys) or 1
    return dict(a=a, b=b, c=c, r2=max(0.0, 1 - res / tot) if flag != "low_price_variation" else 0.0, flag=flag)

def demand(model, price, comp_avg, demand_shift=0.0):
    return math.exp(model["a"] + model["b"] * math.log(price) + model["c"] * math.log(comp_avg)) * (1 + demand_shift)

def simulate(model, meta, price, comp_avg, comp_shift=0.0, demand_shift=0.0, days=30):
    q = min(demand(model, price, comp_avg * (1 + comp_shift), demand_shift) * days, meta["stock"])
    rev = q * price; profit = q * (price - meta["cost"])
    return dict(price=round(price, 2), units=round(q), revenue=round(rev), profit=round(profit),
                margin=round((price - meta["cost"]) / price * 100, 1), sell_through=round(q / meta["stock"] * 100, 1))

def curve(model, meta, comp_avg, lo, hi, n=40, **kw):
    return [simulate(model, meta, lo + (hi - lo) * i / n, comp_avg, **kw) for i in range(n + 1)]

def optimize(model, meta, cur, comp, strategy="balanced", min_margin=.15, max_change=.15, comp_cap=1.12, days=30):
    w = {"profit": 0, "balanced": .5, "revenue": 1}[strategy]
    cavg = sum(comp.values()) / len(comp); lo = max(cur * (1 - max_change), meta["cost"] * (1 + min_margin))
    hi = min(cur * (1 + max_change), min(comp.values()) * comp_cap)
    if hi < lo: hi = lo
    best = None
    for i in range(61):
        p = lo + (hi - lo) * i / 60; s = simulate(model, meta, p, cavg, days=days); obj = s["profit"] + w * .25 * s["revenue"]
        if best is None or obj > best[0]: best = (obj, p, s)
    base = simulate(model, meta, cur, cavg, days=days); p, s = best[1], best[2]
    why = [f"Elasticity {model['b']:.2f} ({'elastic' if model['b'] < -1 else 'inelastic'}); model R²={model['r2']:.2f}.",
           f"Cheapest competitor ${min(comp.values()):.2f}, avg ${cavg:.2f}; cap {comp_cap:.2f}x of lowest.",
           f"Guardrails: margin ≥ {min_margin:.0%}, move ≤ {max_change:.0%}, strategy '{strategy}'."]
    return dict(price=round(p, 2), expected=s, baseline=base, profit_delta=s["profit"] - base["profit"],
                revenue_delta=s["revenue"] - base["revenue"], reasons=why)

def ask(question, hist, models, prices, metas):
    q = question.lower(); sku = next((k for k, m in metas.items() if m["name"].lower().split()[0] in q or k.lower() in q), None)
    if not sku:  # default: worst unit trend
        def trend(k): r = hist[k]; return sum(x["units"] for x in r[-14:]) / max(1, sum(x["units"] for x in r[-28:-14]))
        sku = min(hist, key=trend)
    r = hist[sku]; l, pv = r[-14:], r[-28:-14]; m = metas[sku]; mod = models[sku]
    u1, u0 = sum(x["units"] for x in l), sum(x["units"] for x in pv); ch = (u1 / u0 - 1) * 100
    comp = sum(x["cavg"] for x in l) / 14; ours = prices[sku]; gap = (ours / comp - 1) * 100
    promos = sum(len(x["promo"]) for x in l); ev = [
        f"Units last 14d: {u1} vs {u0} prior ({ch:+.1f}%).",
        f"Our price ${ours:.2f} vs competitor avg ${comp:.2f} ({gap:+.1f}% gap).",
        f"{promos} competitor promo-days in last 14 days.",
        f"Estimated elasticity {mod['b']:.2f}; cross-price effect {mod['c']:.2f} (R² {mod['r2']:.2f})."]
    drv = []
    if gap > 3: drv.append("we are priced above the market")
    if promos >= 3: drv.append("competitor promotions are pulling demand away")
    if not drv: drv.append("no single price-driven cause stands out; check stock, seasonality, or marketing")
    return dict(sku=sku, product=m["name"], answer=f"{m['name']}: " + "; ".join(drv) + ".", evidence=ev)
