# PricePilot (Streamlit Edition) - AI Pricing Intelligence

Dynamic pricing + competitor intelligence: elasticity engine, AI price optimizer, what-if Simulation Studio,
approval workflow, market agent, audit trail, and CSV upload with a downloadable template.

## Run locally (VS Code)
    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    streamlit run app.py            -> opens http://localhost:8501

    python tests/test_core.py       (logic tests)

## Deploy free on Streamlit Community Cloud
1. Push this folder to a public GitHub repo (app.py must be at the repo root).
2. Go to share.streamlit.io, sign in with GitHub, click "Create app".
3. Pick the repo, branch `main`, main file `app.py`, then Deploy.
4. You get a public link like https://your-name-pricepilot.streamlit.app. Share it on LinkedIn.

## Using your own data
Open **Data Upload**, download the template, fill it, upload it, review the preview, click **Train models and apply**.
Required: date, sku, our_price, unit_cost, units_sold + 1-8 columns named comp_<name>_price.
Optional: product_name, category, stock. Daily rows, 20+ days per product (60+ recommended), with price variation.
Each visitor has an isolated session, so uploads never affect other visitors. Data is not stored on the server.

## Layout
    app.py            UI (Streamlit + Plotly)
    core/engine.py    demand model, optimizer, simulator, market agent
    core/data.py      CSV validation, training, template
    core/workflow.py  per-session approvals, execution, audit
    tests/            unit tests        assets/favicon.png

Designed & developed by **Mohamed Riyaz S.**
