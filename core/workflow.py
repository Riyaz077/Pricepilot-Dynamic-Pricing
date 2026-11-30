"""Per-session pricing workflow (recommend -> approve -> execute -> measure) and dashboard aggregates."""
import random, time
from . import engine as E

APPROVAL_LIMIT = .08

def fresh(S, ds):
    S["ds"] = ds; S["prices"] = {k: m["list"] for k, m in ds["meta"].items()}
    S["recs"] = []; S["audit"] = []; S["nid"] = 1; S["chat"] = []; S["ver"] = S.get("ver", 0) + 1

def log(S, actor, event, sku, detail):
    S["audit"].insert(0, dict(Time=time.strftime("%H:%M:%S"), Actor=actor, Event=event, SKU=sku, Detail=str(detail)))

def overview(ds, prices):
    items = []
    for k, m in ds["meta"].items():
        r = ds["hist"][k]; comp = r[-1]["comp"]; cavg = sum(comp.values()) / len(comp); mod = ds["models"][k]
        l, p = sum(x["units"] for x in r[-14:]), sum(x["units"] for x in r[-28:-14]) or 1
        items.append(dict(m, price=prices[k], comp=comp, cavg=cavg, gap=(prices[k] / cavg - 1) * 100, elasticity=mod["b"], r2=mod["r2"], flag=mod.get("flag"),
                          trend=(l / p - 1) * 100, promos=r[-1]["promo"], proj=E.simulate(mod, m, prices[k], cavg)))
    return dict(items=items, revenue=sum(i["proj"]["revenue"] for i in items), profit=sum(i["proj"]["profit"] for i in items),
                alerts=sum(1 for i in items if i["gap"] > 5 or i["promos"]))

def generate(S, strategy, min_margin, max_change):
    ds = S["ds"]; n = 0
    for sku, m in ds["meta"].items():
        if any(r["sku"] == sku and r["status"] == "pending" for r in S["recs"]): continue
        cur = S["prices"][sku]; o = E.optimize(ds["models"][sku], m, cur, ds["hist"][sku][-1]["comp"], strategy, min_margin, max_change)
        if abs(o["price"] / cur - 1) < .01: continue
        S["recs"].insert(0, dict(id=S["nid"], sku=sku, product=m["name"], old=cur, new=o["price"], exp_profit=o["profit_delta"], exp_rev=o["revenue_delta"],
                                 status="pending", needs_manager=abs(o["price"] / cur - 1) > APPROVAL_LIMIT, reasons=o["reasons"], realized=None))
        log(S, "ai-engine", "recommendation_created", sku, dict(old=round(cur, 2), new=o["price"], profit_delta=round(o["profit_delta"]))); S["nid"] += 1; n += 1
    return n

def decide(S, rid, decision, actor, role):
    r = next((x for x in S["recs"] if x["id"] == rid and x["status"] == "pending"), None)
    if not r: return dict(error="Recommendation is not pending.")
    if decision == "approve" and r["needs_manager"] and role != "manager":
        log(S, actor, "approval_denied_role", r["sku"], dict(id=rid)); return dict(error="Changes above 8% need the Manager role.")
    if decision == "approve":
        S["prices"][r["sku"]] = r["new"]; r["status"] = "executed"; log(S, actor, "price_changed", r["sku"], dict(id=rid, old=r["old"], new=r["new"]))
    else:
        r["status"] = "rejected"; log(S, actor, "rejected", r["sku"], dict(id=rid))
    return dict(ok=True)

def advance(S, days=7, seed=None):
    rnd = random.Random(seed); done = 0
    for r in S["recs"]:
        if r["status"] != "executed" or r["realized"] is not None: continue
        m = S["ds"]["meta"][r["sku"]]
        def prof(p): return sum(m["base"] * (p / m["list"]) ** m["true_e"] * rnd.uniform(.94, 1.06) * (p - m["cost"]) for _ in range(days))
        r["realized"] = prof(r["new"]) - prof(r["old"]); done += 1
        log(S, "system", "impact_measured", r["sku"], dict(id=r["id"], expected_30d=round(r["exp_profit"]), realized_7d=round(r["realized"])))
    return done
