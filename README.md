# 🛒 E-Commerce Sales Analytics

> **A complete, industry-style data analytics portfolio project**  
> Uncovering what drives revenue — and what's costing the business.

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.1-150458?logo=pandas)](https://pandas.pydata.org)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.12-4C72B0)](https://seaborn.pydata.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit)](https://streamlit.io)
[![SQL](https://img.shields.io/badge/SQL-12%20Queries-orange?logo=postgresql)](sql/sales_queries.sql)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## 🎯 Business Problem

A global e-commerce company processed **10,000 orders in 2023** across 8 countries and 8 product categories. Despite growing order volumes, the business is seeing:

- **12% return/cancellation rate** causing ~$87K in lost revenue
- **Declining margins** due to deep discounting strategies
- **Uneven growth** — heavy US dependency, under-leveraged international markets

**This project answers:**
- Which product categories and countries generate the most revenue?
- When do customers buy, and what drives high-value orders?
- Are discounts helping or hurting the bottom line?
- What shipping and payment patterns signal operational risk?

---

## 📁 Project Structure

```
ecommerce-sales-analytics/
│
├── data/
│   ├── raw/                    # Original synthetic dataset (10K orders)
│   └── processed/              # Cleaned and feature-engineered CSV
│
├── notebooks/
│   └── sales_analysis.ipynb    # End-to-end Jupyter notebook
│
├── scripts/
│   ├── generate_data.py        # Synthetic data generator
│   ├── data_cleaning.py        # Preprocessing pipeline
│   └── eda_analysis.py         # EDA + visualization script
│
├── sql/
│   └── sales_queries.sql       # 12 business SQL queries
│
├── dashboard/
│   └── streamlit_app.py        # Interactive Streamlit dashboard
│
├── visualizations/             # Saved PNG charts
├── insights.md                 # Business insights and recommendations
├── requirements.txt
└── README.md
```

---

## 🔍 Key Insights

| # | Insight | Impact |
|---|---------|--------|
| 1 | Electronics drives 22% of total revenue | Upsell & bundle strategy |
| 2 | USA generates 30% of global revenue | Loyalty program opportunity |
| 3 | Q4 accounts for 30% of annual revenue | Inventory pre-positioning |
| 4 | Returns & cancellations = $87K lost | Reduce via UX + descriptions |
| 5 | Discounts >20% reduce avg order value | Cap promotions at 15% |
| 6 | Weekend AOV is 12% higher than weekday | Target weekend flash sales |

> See [insights.md](insights.md) for the full analysis.

---

## 📊 Visualizations

| Chart | Description |
|-------|-------------|
| `01_monthly_revenue.png` | Revenue trend across 12 months |
| `02_category_revenue.png` | Bar chart — revenue per product category |
| `03_country_revenue.png` | Horizontal bar — revenue by country |
| `04_payment_methods.png` | Pie + bar — payment method breakdown |
| `05_discount_impact.png` | Dual-axis — discount vs order value |
| `06_shipping_status.png` | Pie — order fulfillment status |
| `07_category_month_heatmap.png` | Heatmap — category × month revenue |
| `08_ratings.png` | Rating distribution and per-category avg |

---

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| Pandas | Data manipulation |
| NumPy | Synthetic data generation |
| Matplotlib / Seaborn | Static visualizations |
| Plotly | Interactive charts (dashboard) |
| Streamlit | Web dashboard |
| SQL (MySQL) | Business queries |
| Jupyter Notebook | End-to-end narrative |

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Anil-10/ecommerce-sales-analytics.git
cd ecommerce-sales-analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate synthetic data
python scripts/generate_data.py

# 4. Run data cleaning
python scripts/data_cleaning.py

# 5. Run EDA (saves plots to visualizations/)
python scripts/eda_analysis.py

# 6. Launch interactive dashboard
streamlit run dashboard/streamlit_app.py

# 7. Open notebook
jupyter notebook notebooks/sales_analysis.ipynb
```

---

## 📈 Dataset Overview

| Feature | Description |
|---------|-------------|
| OrderID | Unique order identifier |
| CustomerID | Anonymized customer ID |
| OrderDate | Date of purchase (2023) |
| Category | Product category (8 types) |
| UnitPrice | Price per unit ($) |
| Quantity | Items per order |
| DiscountPct | Discount applied (0–30%) |
| TotalPrice | Final order value after discount |
| Country | Customer country (8 countries) |
| PaymentMethod | Payment channel used |
| ShippingStatus | Order fulfillment status |
| Rating | Customer satisfaction score (1–5) |

---

## 👤 Author

**Anil** | Aspiring Data Analyst  
📧 anilsabavat512@gmail.com  
🔗 [GitHub](https://github.com/Anil-10)

---

*Built as part of a data analytics portfolio. Dataset is synthetic and generated for educational purposes.*
