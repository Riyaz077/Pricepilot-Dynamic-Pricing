import os
import pandas as pd, plotly.graph_objects as go, streamlit as st
from PIL import Image
from core import engine as E, data as D, workflow as W

ROOT = os.path.dirname(os.path.abspath(__file__))
st.set_page_config(page_title="PricePilot | AI Pricing Intelligence", page_icon=Image.open(os.path.join(ROOT, "assets", "favicon.png")), layout="wide")
st.markdown("""<style>
.stApp{background:radial-gradient(900px 500px at 85% -10%,rgba(124,140,255,.22),transparent),radial-gradient(700px 500px at -5% 105%,rgba(176,108,255,.18),transparent),#070b1a}
[data-testid="stSidebar"]{background:rgba(10,15,36,.92);border-right:1px solid rgba(120,140,220,.16)}
[data-testid="stMetric"]{background:rgba(20,28,58,.62);border:1px solid rgba(120,140,220,.2);border-top:3px solid #7c8cff;border-radius:16px;padding:16px 18px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
[data-testid="stMetricValue"]{font-size:1.7rem;font-weight:700}
.stButton>button,.stDownloadButton>button{border-radius:12px;border:1px solid rgba(124,140,255,.4);font-weight:600;transition:.2s}
.stButton>button[kind="primary"]{background:linear-gradient(135deg,#7c8cff,#b06cff);border:0;color:#fff}
.stButton>button:hover,.stDownloadButton>button:hover{transform:translateY(-2px);border-color:#b06cff}
.brand{font-size:1.5rem;font-weight:800;letter-spacing:-.5px}.brand span,.grad{background:linear-gradient(90deg,#7c8cff,#b06cff);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:#93a0c9;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;margin-bottom:1rem}
h1,h2,h3{letter-spacing:-.5px}.live{display:inline-block;padding:4px 12px;border:1px solid rgba(120,140,220,.25);border-radius:99px;color:#93a0c9;font-size:.8rem;margin-bottom:.8rem}
.foot{position:fixed;left:0;right:0;bottom:0;z-index:99;padding:12px 0 14px;text-align:center;color:#93a0c9;font-size:.82rem;background:linear-gradient(0deg,#070b1a 65%,rgba(7,11,26,0));pointer-events:none}.foot b{font-size:.95rem}
@media(min-width:992px){.foot{padding-left:21rem}}
.block-container{padding-bottom:6rem!important}
[data-testid="stSidebar"] .block-container,[data-testid="stSidebarUserContent"]{padding-top:1.6rem}
.side-h{color:#6f7fb0;font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;margin:.2rem 0 .6rem .2rem}
[data-testid="stSidebar"] div[role="radiogroup"]{gap:.3rem}
[data-testid="stSidebar"] div[role="radiogroup"] label{width:100%;padding:.68rem .9rem;border-radius:12px;border:1px solid transparent;transition:.2s;cursor:pointer}
[data-testid="stSidebar"] div[role="radiogroup"] label>div:first-child{display:none}
[data-testid="stSidebar"] div[role="radiogroup"] label:hover{background:rgba(124,140,255,.12);transform:translateX(3px)}
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked){background:linear-gradient(90deg,rgba(124,140,255,.32),rgba(176,108,255,.14));border-color:rgba(124,140,255,.45);box-shadow:0 6px 18px rgba(124,140,255,.15)}
[data-testid="stSidebar"] div[role="radiogroup"] label p{font-weight:600;font-size:.95rem}
.chip{margin-top:1.2rem;padding:9px 12px;border-radius:12px;border:1px solid rgba(120,140,220,.2);background:rgba(124,140,255,.08);color:#93a0c9;font-size:.78rem}
</style>""", unsafe_allow_html=True)

@st.cache_data(show_spinner=False)
def demo(): return D.restore_demo()

S = st.session_state
if "ds" not in S:
    h, m, meta, info = demo(); W.fresh(S, dict(hist=h, models=m, meta=meta, info=info))
ds = S["ds"]; money = lambda n: f"${n:,.0f}"

def style(fig, h=330):
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", height=h, margin=dict(l=10, r=10, t=30, b=10), legend=dict(orientation="h", y=1.12))
    return fig

def pick_product(key):
    return st.selectbox("Product", list(ds["meta"]), format_func=lambda k: ds["meta"][k]["name"], key=key)

def page_cc():
    ov = W.overview(ds, S["prices"]); c = st.columns(4)
    c[0].metric("Projected 30d revenue", money(ov["revenue"])); c[1].metric("Projected 30d profit", money(ov["profit"]))
    c[2].metric("Pending approvals", sum(r["status"] == "pending" for r in S["recs"])); c[3].metric("Market alerts", ov["alerts"])
    rows = []
    for i in ov["items"]:
        sig = ([f"Promo: {', '.join(i['promos'])}"] if i["promos"] else []) + (["Overpriced"] if i["gap"] > 5 else []) + (["Low-confidence model"] if i["flag"] else [])
        rows.append({"Product": i["name"], "SKU": i["sku"], "Our price": round(i["price"], 2), **{k: round(v, 2) for k, v in i["comp"].items()},
                     "Gap vs market %": round(i["gap"], 1), "Elasticity": round(i["elasticity"], 2), "R2": round(i["r2"], 2), "14d trend %": round(i["trend"], 1), "Signals": " | ".join(sig)})
    st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    sku = pick_product("cc_p"); r = ds["hist"][sku]; dates = [x["date"] for x in r]
    fig = go.Figure([go.Scatter(x=dates, y=[x["price"] for x in r], name="Our price", line=dict(color="#7c8cff", width=3)),
                     go.Scatter(x=dates, y=[x["cavg"] for x in r], name="Competitor avg", line=dict(color="#ffc857", width=3))])
    st.plotly_chart(style(fig.update_layout(title="Price vs competitor average")), use_container_width=True)
    st.plotly_chart(style(go.Figure(go.Bar(x=dates, y=[x["units"] for x in r], marker_color="#b06cff")).update_layout(title="Units sold per day"), 220), use_container_width=True)

def page_sim():
    sku = pick_product("sim_p"); m = dict(ds["meta"][sku]); cur = float(S["prices"][sku]); model = ds["models"][sku]; comp = ds["hist"][sku][-1]["comp"]
    cavg = sum(comp.values()) / len(comp); v = S["ver"]; L, R = st.columns([1, 1.7])
    with L:
        st.markdown("##### Scenario controls")
        price = st.slider("Selling price ($)", round(cur * .7, 2), round(cur * 1.3, 2), round(cur, 2), step=max(.01, round(cur * .002, 2)), key=f"pr{v}{sku}")
        cs = st.slider("Competitor price shift (%)", -20, 20, 0, key=f"cs{v}{sku}") / 100
        dsft = st.slider("Demand shift (%)", -30, 30, 0, key=f"dm{v}{sku}") / 100
        m["cost"] = st.slider("Unit cost ($)", round(max(m["cost"], .01) * .5, 2), round(max(m["cost"], .01) * 1.5, 2), float(max(m["cost"], .01)), key=f"co{v}{sku}")
        m["stock"] = st.slider("Available stock", 1, max(int(m["stock"] * 2), 10), int(m["stock"]), key=f"st{v}{sku}")
        days = st.slider("Horizon (days)", 7, 90, 30, key=f"dy{v}{sku}")
        strat = st.selectbox("AI strategy", ["balanced", "profit", "revenue"], key=f"sg{v}{sku}")
        mm = st.slider("Minimum margin (%)", 0, 50, 15, key=f"mm{v}{sku}") / 100
    kw = dict(comp_shift=cs, demand_shift=dsft, days=days)
    base = E.simulate(model, m, cur, cavg, **kw); sc = E.simulate(model, m, price, cavg, **kw); cv = E.curve(model, m, cavg, cur * .7, cur * 1.3, **kw)
    opt = E.optimize(model, m, cur, {c: x * (1 + cs) for c, x in comp.items()}, strat, mm, .3, 1.5, days)
    with R:
        a = st.columns(2); a[0].metric("Revenue", money(sc["revenue"]), money(sc["revenue"] - base["revenue"])); a[1].metric("Profit", money(sc["profit"]), money(sc["profit"] - base["profit"]))
        b = st.columns(3); b[0].metric("Units", f"{sc['units']:,}"); b[1].metric("Margin", f"{sc['margin']}%"); b[2].metric("AI optimum price", f"${opt['price']:.2f}", f"{money(opt['expected']['profit'] - sc['profit'])} profit")
        fig = go.Figure(go.Scatter(x=[x["price"] for x in cv], y=[x["profit"] for x in cv], line=dict(color="#7c8cff", width=3), name="Profit"))
        fig.add_vline(x=price, line_dash="dash", line_color="#ffc857", annotation_text="Scenario"); fig.add_vline(x=opt["price"], line_dash="dash", line_color="#2fe0a4", annotation_text="AI optimum")
        st.plotly_chart(style(fig.update_layout(title="Profit vs price", xaxis_title="Price ($)", yaxis_title="Profit ($)"), 380), use_container_width=True)
        st.caption(f"Elasticity {model['b']:.2f} | R2 {model['r2']:.2f}" + (" | low-confidence model (little price variation)" if model.get("flag") else ""))

def page_wf(role):
    c = st.columns(4); strat = c[0].selectbox("Strategy", ["balanced", "profit", "revenue"]); mm = c[1].slider("Min margin %", 0, 50, 15) / 100; mc = c[2].slider("Max price move %", 2, 30, 15) / 100
    c[3].write(""); c[3].write("")
    if c[3].button("Generate recommendations", type="primary"): st.toast(f"{W.generate(S, strat, mm, mc)} new recommendation(s)")
    if st.button("Advance 7 days and measure impact"): st.toast(f"Measured {W.advance(S)} change(s)")
    pend = [r for r in S["recs"] if r["status"] == "pending"]; st.markdown(f"#### Pending approvals ({len(pend)})")
    for r in pend:
        with st.container(border=True):
            a, b, d = st.columns([3, 1, 1]); a.markdown(f"**{r['product']}**  \n${r['old']:.2f} to **${r['new']:.2f}**" + ("  |  needs Manager" if r["needs_manager"] else "") + f"  \nExpected 30d profit: {money(r['exp_profit'])}"); a.caption(" ".join(r["reasons"]))
            if b.button("Approve", key=f"a{r['id']}"):
                res = W.decide(S, r["id"], "approve", f"{role}@demo", role)
                if res.get("error"): st.error(res["error"])
                else: st.rerun()
            if d.button("Reject", key=f"r{r['id']}"): W.decide(S, r["id"], "reject", f"{role}@demo", role); st.rerun()
    done = [dict(ID=r["id"], Product=r["product"], Old=round(r["old"], 2), New=round(r["new"], 2), Status=r["status"], Expected_30d=round(r["exp_profit"]), Realized_7d=None if r["realized"] is None else round(r["realized"])) for r in S["recs"] if r["status"] != "pending"]
    if done: st.markdown("#### Decision history"); st.dataframe(pd.DataFrame(done), use_container_width=True, hide_index=True)

def page_agent():
    st.caption("Ask things like: Why is Aero losing market share? / What is happening with Volt?")
    with st.form("ask", clear_on_submit=True):
        c = st.columns([5, 1]); q = c[0].text_input("Your question", placeholder="Why is Aero losing market share?", label_visibility="collapsed")
        asked = c[1].form_submit_button("Ask", type="primary", use_container_width=True)
    if asked and q.strip(): S["chat"].append((q, E.ask(q, ds["hist"], ds["models"], S["prices"], ds["meta"])))
    for q, a in reversed(S["chat"]):
        with st.chat_message("user"): st.write(q)
        with st.chat_message("assistant"):
            st.markdown(f"**{a['answer']}**")
            for e in a["evidence"]: st.markdown("- " + e)

def page_upload():
    i = ds["info"]; L, R = st.columns([1, 1.4])
    with L:
        st.markdown(f"##### Current dataset: {'Demo data' if i['source'] == 'demo' else 'Your data'}")
        st.write(f"**{i['products']}** products | **{i['rows']:,}** rows | **{len(i['comps'])}** competitors"); st.caption(f"{i['start']} to {i['end']} | {', '.join(i['comps'])}")
        for w in i["warnings"]: st.warning(w)
        st.download_button("Download sample CSV template", D.template_csv(), "pricepilot_template.csv", "text/csv")
        if st.button("Restore demo data"): h, m, meta, info = demo(); W.fresh(S, dict(hist=h, models=m, meta=meta, info=info)); st.rerun()
        st.markdown("**Required:** date, sku, our_price, unit_cost, units_sold + 1-8 columns named `comp_<name>_price`.  \n**Optional:** product_name, category, stock.  \nDaily rows, 20+ days per product (60+ recommended), with some price variation.")
    with R:
        up = st.file_uploader("Upload your CSV", type=["csv"])
        if up:
            p = D.parse(up.getvalue().decode("utf-8-sig", errors="replace")); sm = D.summary(p)
            for e in sm["errors"]: st.error(e)
            for w in sm["warnings"]: st.warning(w)
            if not sm["errors"]:
                s = sm["stats"]; st.success(f"Valid structure: {s['products']} products, {s['rows']:,} rows, {s['start']} to {s['end']}, competitors: {', '.join(s['competitors'])}")
                st.dataframe(pd.DataFrame(sm["preview"]), use_container_width=True, hide_index=True)
                if st.button("Train models and apply", type="primary"):
                    h, m, meta, info = D.build(p); W.fresh(S, dict(hist=h, models=m, meta=meta, info=info)); st.rerun()

def page_audit():
    if S["audit"]: st.dataframe(pd.DataFrame(S["audit"]), use_container_width=True, hide_index=True)
    else: st.info("No decisions yet. Generate and approve recommendations in Pricing Workflow.")

ICONS = {"Command Center": "📊", "Simulation Studio": "🧪", "Pricing Workflow": "⚙️", "Market Agent": "💬", "Data Upload": "📤", "Audit Trail": "🧾"}
with st.sidebar:
    st.markdown('<div class="brand">&#9670; Price<span>Pilot</span></div><div class="sub">AI Pricing Intelligence</div><div class="side-h">Workspace</div>', unsafe_allow_html=True)
    page = st.radio("Navigate", list(ICONS), format_func=lambda p: f"{ICONS[p]}  {p}", label_visibility="collapsed")
    st.markdown('<div class="side-h" style="margin-top:1.6rem">Access</div>', unsafe_allow_html=True)
    role = st.selectbox("Acting as", ["analyst", "manager"], format_func=str.capitalize)
    st.markdown(f'<div class="chip">{"Demo data" if ds["info"]["source"] == "demo" else "Your data"} &middot; {ds["info"]["products"]} products</div>', unsafe_allow_html=True)
st.markdown('<div class="live">&#9679; Live market feed | PricePilot Enterprise</div>', unsafe_allow_html=True)
st.title(page)
{"Command Center": page_cc, "Simulation Studio": page_sim, "Pricing Workflow": lambda: page_wf(role), "Market Agent": page_agent, "Data Upload": page_upload, "Audit Trail": page_audit}[page]()
st.markdown('<div class="foot">Designed &amp; developed by <b class="grad">Mohamed Riyaz S.</b> &nbsp;|&nbsp; &copy; 2026 PricePilot &middot; AI-Powered Dynamic Pricing &amp; Competitor Intelligence</div>', unsafe_allow_html=True)
