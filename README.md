# PricePilot — AI Pricing Intelligence

<p align="center">
  <strong>Intelligent Pricing. Competitive Insights. Smarter Decisions.</strong>
</p>

<p align="center">
  A data-driven pricing intelligence platform that combines demand elasticity modeling, AI-powered price optimization, competitor intelligence, and interactive simulation to help businesses make smarter pricing decisions.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Visualization-Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white" />
  <img src="https://img.shields.io/badge/Data-CSV-217346?style=flat-square&logo=microsoftexcel&logoColor=white" />
  <img src="https://img.shields.io/badge/Deployment-Streamlit%20Cloud-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Active-success?style=flat-square" />
</p>

---

## Overview

**PricePilot** is an AI-powered pricing intelligence application designed to transform historical sales data and competitor pricing information into actionable pricing strategies.

The platform integrates demand modeling, price elasticity analysis, intelligent price recommendations, competitor monitoring, and scenario-based simulations into a unified interactive environment.

Rather than relying on static pricing rules or manual calculations, PricePilot enables users to understand how pricing decisions influence demand, revenue, and profitability while evaluating alternative pricing strategies before implementation.

Built with Python and Streamlit, the application provides an interactive business intelligence experience with configurable data uploads, model training, pricing recommendations, approval workflows, and decision tracking.

### Core Capabilities

- **Demand Elasticity Engine:** Analyzes the relationship between product prices and customer demand.
- **AI Price Optimizer:** Generates data-driven pricing recommendations using demand and profitability considerations.
- **Competitor Intelligence:** Evaluates competitor pricing and identifies market positioning opportunities.
- **Simulation Studio:** Enables what-if analysis to compare alternative pricing scenarios.
- **Approval Workflow:** Supports controlled review and approval of proposed pricing changes.
- **Market Agent:** Provides market-oriented insights and pricing intelligence.
- **Audit Trail:** Maintains a record of pricing decisions and workflow activities.
- **Custom Data Integration:** Allows users to upload their own CSV datasets, validate data, retrain models, and refresh application insights.

---

## Table of Contents

1. [Project Highlights](#project-highlights)
2. [Application Features](#application-features)
3. [How PricePilot Works](#how-pricepilot-works)
4. [Application Modules](#application-modules)
5. [Technology Stack](#technology-stack)
6. [System Architecture](#system-architecture)
7. [Project Structure](#project-structure)
8. [Dataset Requirements](#dataset-requirements)
9. [Using Your Own Dataset](#using-your-own-dataset)
10. [Installation and Setup](#installation-and-setup)
11. [Running the Application](#running-the-application)
12. [Running Tests](#running-tests)
13. [Deployment](#deployment)
14. [Data Privacy and Session Isolation](#data-privacy-and-session-isolation)
15. [Business Applications](#business-applications)
16. [Future Enhancements](#future-enhancements)
17. [Author](#author)
18. [License](#license)

---

## Project Highlights

| Capability | Description |
|---|---|
| Dynamic Pricing | Data-driven product pricing recommendations |
| Price Elasticity | Understands price sensitivity and demand relationships |
| AI Optimization | Identifies potential revenue and profit improvements |
| Competitor Analysis | Compares product prices against market competitors |
| Scenario Simulation | Evaluates alternative pricing strategies |
| Market Intelligence | Generates actionable market-oriented insights |
| Approval Management | Introduces a structured pricing approval process |
| Audit Logging | Tracks pricing decisions and workflow activities |
| CSV Integration | Supports custom datasets through CSV uploads |
| Interactive Dashboard | Presents pricing intelligence through interactive visualizations |

### What Makes PricePilot Different?

PricePilot brings multiple pricing intelligence capabilities together instead of treating pricing optimization as an isolated mathematical problem.

Its workflow connects:

**Historical Data → Demand Analysis → Price Optimization → Competitor Intelligence → Scenario Simulation → Approval → Decision Tracking**

This creates a more comprehensive pricing decision-support environment.

---

## Application Features

### 1. Dynamic Pricing Intelligence

PricePilot helps businesses evaluate and optimize product prices using historical sales performance, cost information, demand behavior, and competitor pricing.

The pricing engine considers relevant product-level information to support informed pricing decisions.

Key capabilities:

- Analyze historical product pricing and sales.
- Evaluate demand responses to price changes.
- Identify potential pricing opportunities.
- Generate recommended selling prices.
- Compare current and suggested prices.
- Evaluate pricing decisions against cost and profitability considerations.

### 2. Demand Elasticity Engine

The elasticity engine analyzes how changes in product prices relate to changes in sales volume.

Price elasticity is an important economic measure that helps businesses understand customer price sensitivity.

The conventional price elasticity of demand formula is:

\[
E_d = \frac{\%\ Change\ in\ Quantity\ Demanded}
{\%\ Change\ in\ Price}
\]

Interpretation:

| Elasticity | Interpretation |
|---|---|
| \|E\| > 1 | Elastic demand |
| \|E\| < 1 | Inelastic demand |
| \|E\| = 1 | Unit elastic demand |
| E = 0 | Perfectly inelastic demand |

Key capabilities:

- Estimate demand sensitivity to price changes.
- Analyze historical price and sales relationships.
- Identify products with different elasticity characteristics.
- Support price optimization using demand behavior.
- Provide insights into potential demand changes.

### 3. AI Price Optimizer

The AI Price Optimizer translates pricing and demand information into actionable price recommendations.

It evaluates relevant business variables to identify pricing opportunities while considering profitability and market competitiveness.

Key capabilities:

- Generate optimized product price recommendations.
- Evaluate current versus recommended prices.
- Consider product costs and demand behavior.
- Support revenue and profit-oriented pricing decisions.
- Provide a foundation for evaluating pricing alternatives.

The optimizer is designed to support business decisions rather than automatically changing live product prices.

### 4. Competitor Intelligence

PricePilot incorporates competitor pricing information to help businesses understand their relative market position.

Users can upload competitor price information alongside their own historical product data.

Key capabilities:

- Compare product prices with competitor prices.
- Evaluate competitive pricing positions.
- Identify pricing gaps.
- Analyze competitor price variations.
- Support market-aware pricing recommendations.

Competitor information is supplied through the uploaded dataset.

### 5. Simulation Studio — What-If Analysis

The Simulation Studio allows users to evaluate hypothetical pricing changes before making actual pricing decisions.

It provides an interactive environment for comparing alternative pricing scenarios.

Key capabilities:

- Experiment with different selling prices.
- Evaluate potential demand changes.
- Compare revenue outcomes.
- Assess profitability implications.
- Examine alternative pricing strategies.
- Support more informed pricing decisions.

The simulation environment helps answer questions such as:

- What happens if a product price increases by 5%?
- How might a price reduction influence sales volume?
- Which pricing scenario offers a better profit outcome?
- How does a proposed price compare with competitor pricing?

### 6. Approval Workflow

PricePilot includes a structured approval workflow for managing proposed pricing decisions.

Instead of treating every recommendation as an immediately executable change, the application supports a review-oriented decision process.

Key capabilities:

- Review proposed pricing decisions.
- Manage pricing approval states.
- Support controlled execution of approved decisions.
- Maintain workflow-level decision records.

This introduces an additional layer of governance into the pricing optimization process.

### 7. Market Agent

The Market Agent provides market-oriented pricing intelligence using available product and competitor information.

It helps interpret pricing conditions and identify potential opportunities for strategic decisions.

Key capabilities:

- Surface competitor-related pricing insights.
- Highlight potential market positioning opportunities.
- Support pricing strategy evaluation.
- Present relevant information for decision-making.

### 8. Audit Trail

The audit trail provides visibility into pricing workflow activities and decision history.

It supports accountability by maintaining records of relevant pricing operations.

Key capabilities:

- Track pricing-related activities.
- Record workflow events.
- Support review of approval and execution activities.
- Provide historical decision visibility.

### 9. Custom CSV Data Upload

PricePilot supports custom dataset integration through a dedicated **Data Upload** page.

Users can replace the default dataset with their own historical sales and competitor pricing information.

The upload workflow includes:

1. Download a sample CSV template.
2. Prepare a dataset using the required column structure.
3. Upload the CSV file.
4. Validate required columns and data structure.
5. Preview the uploaded dataset.
6. Review the data before applying changes.
7. Train the models using the uploaded dataset.
8. Refresh application insights and visualizations.

This makes PricePilot adaptable to different products, datasets, and business environments.

---

## How PricePilot Works

The application follows a structured data-to-decision workflow.

```text
             HISTORICAL SALES DATA
                       |
                       v
              CSV DATA UPLOAD
                       |
                       v
               DATA VALIDATION
                       |
                       v
                DATA PREVIEW
                       |
                       v
              MODEL TRAINING
                       |
                       v
             DEMAND ELASTICITY
                       |
                       v
              PRICE OPTIMIZER
                       |
             +---------+---------+
             |                   |
             v                   v
      COMPETITOR             WHAT-IF
      INTELLIGENCE          SIMULATION
             |                   |
             +---------+---------+
                       |
                       v
              PRICING PROPOSALS
                       |
                       v
              APPROVAL WORKFLOW
                       |
                       v
              DECISION EXECUTION
                       |
                       v
                 AUDIT TRAIL
```

### Processing Workflow

| Stage | Operation |
|---|---|
| 01. Input | Collect historical product, sales, cost, and competitor data |
| 02. Validation | Verify required columns and dataset structure |
| 03. Preparation | Prepare data for analysis and model training |
| 04. Modeling | Train or refit pricing and demand models |
| 05. Analysis | Evaluate demand elasticity and competitive positioning |
| 06. Optimization | Generate data-driven pricing recommendations |
| 07. Simulation | Evaluate hypothetical pricing scenarios |
| 08. Approval | Review and manage proposed pricing decisions |
| 09. Tracking | Maintain pricing activity and audit records |

---

## Application Modules

PricePilot is organized into dedicated application modules that provide different aspects of the pricing intelligence workflow.

| Module | Purpose |
|---|---|
| Dashboard | Centralized overview of pricing performance and insights |
| Demand Analytics | Historical demand and price elasticity analysis |
| Price Optimizer | Data-driven product pricing recommendations |
| Competitor Intelligence | Competitor price comparison and market positioning |
| Simulation Studio | Interactive what-if pricing analysis |
| Approval Workflow | Review and management of pricing proposals |
| Market Agent | Market-oriented pricing insights |
| Audit Trail | Pricing activity and decision tracking |
| Data Upload | Custom CSV integration and model retraining |

*The exact visualizations and available actions depend on the implementation of each application module.*

---

## Technology Stack

PricePilot is developed using a Python-based data science and interactive application stack.

| Technology | Purpose |
|---|---|
| Python | Core programming language and application logic |
| Streamlit | Interactive web application framework |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations and calculations |
| Scikit-learn | Machine learning and model development, where used |
| Plotly | Interactive data visualization |
| CSV | Dataset import and export format |
| Pytest / Python unittest | Automated logic testing, depending on test implementation |
| Git & GitHub | Version control and source code management |
| Streamlit Community Cloud | Cloud deployment and hosting |

---

## System Architecture

PricePilot follows a modular architecture that separates the user interface, data processing, pricing intelligence, and workflow management.

### Architecture Components

**1. Presentation Layer — `app.py`**

Responsible for:

- Streamlit application interface.
- Navigation and page organization.
- Dashboard rendering.
- Interactive charts and visualizations.
- User input and application interactions.
- Data upload and preview interface.

**2. Intelligence Layer — `core/engine.py`**

Responsible for:

- Demand modeling.
- Price elasticity analysis.
- Price optimization.
- Scenario simulation.
- Market intelligence operations.

**3. Data Layer — `core/data.py`**

Responsible for:

- CSV validation.
- Dataset preparation.
- Data preprocessing.
- Model training integration.
- Sample CSV template generation.

**4. Workflow Layer — `core/workflow.py`**

Responsible for:

- Pricing approval management.
- Decision execution workflow.
- Session-level workflow state.
- Audit trail management.

### Architecture Diagram

```text
                 PRICEPILOT APPLICATION
                          |
                          v
                  STREAMLIT INTERFACE
                       app.py
                          |
           +--------------+--------------+
           |              |              |
           v              v              v
       CORE DATA      CORE ENGINE    CORE WORKFLOW
       data.py        engine.py      workflow.py
           |              |              |
           v              v              v
      CSV INPUT       PRICING          APPROVAL
      VALIDATION      INTELLIGENCE     MANAGEMENT
           |              |              |
           v              v              v
      PREPROCESSING   OPTIMIZATION     EXECUTION
           |              |              |
           v              v              v
      MODEL TRAINING  SIMULATION       AUDIT TRAIL
           |              |              |
           +--------------+--------------+
                          |
                          v
                 INTERACTIVE OUTPUTS
                          |
                          v
                 DASHBOARDS & INSIGHTS
```

---

## Project Structure

```text
PricePilot/
│
├── app.py
│
├── core/
│   ├── engine.py
│   ├── data.py
│   └── workflow.py
│
├── tests/
│   └── test_core.py
│
├── assets/
│   └── favicon.png
│
├── requirements.txt
│
└── README.md
```

### File Descriptions

| File / Directory | Description |
|---|---|
| `app.py` | Main Streamlit application and user interface |
| `core/engine.py` | Demand model, pricing optimizer, simulator, and market agent |
| `core/data.py` | CSV validation, data preparation, training, and template generation |
| `core/workflow.py` | Session-level approval, execution, and audit functionality |
| `tests/test_core.py` | Core application logic tests |
| `assets/favicon.png` | Application favicon |
| `requirements.txt` | Python dependencies |
| `README.md` | Project documentation |

---

## Dataset Requirements

PricePilot allows users to upload historical product-level sales data with competitor pricing information.

### Required Columns

The uploaded CSV must contain the following fields:

| Column | Data Type | Description |
|---|---|---|
| `date` | Date | Date of the sales record |
| `sku` | String | Unique product or stock-keeping identifier |
| `our_price` | Numeric | Selling price of the product |
| `unit_cost` | Numeric | Cost per unit |
| `units_sold` | Numeric | Number of units sold |
| `comp_<name>_price` | Numeric | Competitor selling price |

### Competitor Pricing Format

Competitor pricing columns follow a standardized naming convention:

```text
comp_<name>_price
```

Examples:

```csv
comp_amazon_price
comp_flipkart_price
comp_retailer_price
```

PricePilot supports between **1 and 8 competitor pricing columns**.

This allows users to configure competitor information according to their available market data.

### Optional Columns

| Column | Description |
|---|---|
| `product_name` | Product display name |
| `category` | Product category |
| `stock` | Available inventory quantity |

### Dataset Recommendations

| Requirement | Recommendation |
|---|---|
| Data Format | CSV |
| Data Frequency | Daily |
| Minimum History | 20+ days per product |
| Recommended History | 60+ days per product |
| Competitor Columns | 1–8 |
| Price Variation | Recommended |
| Required Product Data | Price, cost, and sales quantity |

**Important:** The dataset should contain sufficient historical variation in selling prices to support meaningful demand analysis. A dataset with constant prices may limit the ability to estimate price sensitivity reliably.

---

## Using Your Own Dataset

PricePilot includes a dedicated CSV upload workflow to make custom data integration straightforward.

### Step 1 — Open Data Upload

Navigate to the **Data Upload** section from the application interface.

### Step 2 — Download the Sample Template

Download the provided CSV template to understand the required structure and column naming conventions.

### Step 3 — Prepare Your Dataset

Populate the template with historical product information, including:

- Sales dates.
- Product identifiers.
- Selling prices.
- Unit costs.
- Units sold.
- Competitor prices.
- Optional product and inventory details.

Ensure competitor columns follow the required naming convention.

### Step 4 — Upload the CSV

Select your prepared CSV file and upload it through the application.

### Step 5 — Validate and Preview

PricePilot checks the dataset structure and required columns, then displays a preview so users can review the uploaded information.

### Step 6 — Train Models and Apply

Click **Train models and apply** to initiate model training using the uploaded dataset.

### Step 7 — Explore Updated Insights

Once the data has been successfully applied, the application refreshes the relevant pricing models, dashboards, analytics, and recommendations.

<details>
<summary><strong>Example CSV structure</strong></summary>

```csv
date,sku,our_price,unit_cost,units_sold,comp_amazon_price,comp_flipkart_price,product_name,category,stock
2026-01-01,SKU001,1200,750,18,1250,1180,Wireless Mouse,Electronics,150
2026-01-02,SKU001,1190,750,20,1240,1170,Wireless Mouse,Electronics,130
2026-01-03,SKU001,1210,750,17,1260,1190,Wireless Mouse,Electronics,113
2026-01-04,SKU001,1180,750,22,1230,1160,Wireless Mouse,Electronics,91
2026-01-05,SKU001,1200,750,19,1250,1180,Wireless Mouse,Electronics,72
```

*Illustrative dataset structure. Replace the sample values with actual historical business data.*

</details>

---

## Installation and Setup

Follow these steps to run PricePilot locally using Visual Studio Code or another Python development environment.

### Prerequisites

Ensure the following tools are installed:

- Python 3.10 or later (subject to dependency compatibility).
- Visual Studio Code.
- Git (optional, for repository management).
- pip package manager.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/PricePilot.git
```

Navigate into the project directory:

```bash
cd PricePilot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

**Local Application URL:**

```text
http://localhost:8501
```

---

## Running the Application

Once launched, users can navigate through the application to access its different pricing intelligence capabilities.

Typical workflow:

1. Open the application dashboard.
2. Explore existing pricing and demand insights.
3. Navigate to Demand Analytics to understand price sensitivity.
4. Use the Price Optimizer to evaluate recommended prices.
5. Explore competitor pricing information.
6. Open Simulation Studio to test alternative pricing scenarios.
7. Review proposed pricing changes through the approval workflow.
8. Examine decision records through the audit trail.
9. Upload a custom dataset when required.

---

## Running Tests

PricePilot includes a dedicated test directory for validating core application logic.

Execute the test suite using:

```bash
python tests/test_core.py
```

The test suite is intended to validate core functionality and help identify regressions during development.

For additional test coverage, the suite can be extended to include:

- CSV validation tests.
- Dataset preprocessing tests.
- Demand model tests.
- Price optimization tests.
- Simulation calculation tests.
- Workflow state tests.
- Approval and audit functionality tests.

---

## Deployment

PricePilot can be deployed using **Streamlit Community Cloud**, allowing users to access the application through a public web URL.

### Deploy on Streamlit Community Cloud

**Step 1 — Create a GitHub Repository**

Create a new public repository on GitHub.

Example repository name:

```text
PricePilot
```

**Step 2 — Push the Project Files**

Ensure the project structure is correctly uploaded, with `app.py` located at the repository root.

Example commands:

```bash
git init
git add .
git commit -m "Initial PricePilot release"
git branch -M main
git remote add origin https://github.com/your-username/PricePilot.git
git push -u origin main
```

**Step 3 — Open Streamlit Community Cloud**

Visit:

https://share.streamlit.io/

Sign in using your GitHub account.

**Step 4 — Create a New Application**

Click **Create app** and select:

| Configuration | Value |
|---|---|
| Repository | Your PricePilot repository |
| Branch | `main` |
| Main file path | `app.py` |

**Step 5 — Deploy**

Click **Deploy** and wait for the application to initialize.

Streamlit Community Cloud will install the dependencies specified in `requirements.txt` and launch the application.

### Deployment URL

After successful deployment, the application receives a public URL similar to:

```text
https://your-name-pricepilot.streamlit.app
```

Replace the example with your actual deployment URL.

**Note:** A public application URL makes the application accessible to others. Avoid committing confidential datasets, credentials, or sensitive business information to the repository.

---

## Data Privacy and Session Isolation

PricePilot is designed to provide isolated application sessions for individual visitors.

### Session Isolation

- Each visitor operates within an independent application session.
- Uploaded datasets are used within the respective session.
- One visitor's uploaded dataset does not affect another visitor's session.
- Pricing workflow state is maintained at the session level.

### Data Handling

The application is designed not to persist uploaded datasets on the server.

However, session isolation and temporary data handling should not be interpreted as a guarantee of complete data security. Deployment configuration, application logs, hosting infrastructure, and session lifecycle behavior should also be reviewed before processing confidential commercial datasets.

---

## Business Applications

PricePilot can support pricing-related decisions across several business environments.

| Industry | Potential Application |
|---|---|
| E-commerce | Competitive product pricing |
| Retail | Store-level pricing optimization |
| Electronics | Competitor price monitoring |
| Consumer Goods | Product demand and price sensitivity |
| Online Marketplaces | Competitive price positioning |
| Inventory Management | Pricing decisions informed by stock availability |
| Distribution | Margin-aware pricing strategies |

### Business Value

PricePilot aims to help businesses:

- Make more informed pricing decisions.
- Understand customer price sensitivity.
- Evaluate competitive market positioning.
- Explore alternative pricing strategies.
- Assess potential revenue and profitability outcomes.
- Introduce structured pricing governance.
- Improve visibility into pricing decisions.

---

## Future Enhancements

Potential areas for extending the PricePilot platform include:

- **Live Competitor Price Tracking:** Integrate external market data sources for automated competitor price monitoring.
- **Advanced Forecasting:** Introduce additional demand forecasting approaches.
- **Multi-Product Optimization:** Optimize pricing across multiple product categories and SKUs.
- **Inventory-Aware Pricing:** Incorporate inventory levels into pricing strategies.
- **Advanced Machine Learning:** Explore more sophisticated predictive models.
- **Automated Pricing Alerts:** Notify users about significant competitor price changes and pricing opportunities.
- **Role-Based Access Control:** Introduce administrator, analyst, and approver roles.
- **Database Integration:** Support persistent storage through relational databases.
- **Advanced Reporting:** Generate downloadable pricing intelligence reports.
- **API Integration:** Enable integration with external e-commerce and business management systems.

---

## Limitations and Considerations

PricePilot is a decision-support application. Its recommendations should be evaluated against real-world business conditions before implementation.

- Model performance depends on the quality and quantity of historical data.
- Limited price variation may affect elasticity estimation.
- Competitor intelligence depends on the accuracy and availability of uploaded competitor prices.
- Historical relationships do not necessarily establish causal effects.
- Simulated outcomes are estimates rather than guaranteed business results.
- Actual pricing decisions should consider market conditions, inventory, customer behavior, and business constraints.

---

## Author

**Mohamed Riyaz S.**

Designed and developed as an AI-driven pricing intelligence and decision-support platform, combining machine learning, data analytics, competitive intelligence, and interactive business applications.

---

## License

This project is available under the terms of the license specified in the repository.

If no license file has been added, the project is currently not explicitly licensed for reuse or redistribution. Add an appropriate `LICENSE` file before publishing it as an open-source project.

---

<p align="center">
  <strong>PricePilot — Smarter Pricing Starts with Better Intelligence.</strong>
  <br/>
  Built with Python, Streamlit, and Data Science.
  <br/><br/>
  <strong>Designed & Developed by Mohamed Riyaz S.</strong>
</p>
