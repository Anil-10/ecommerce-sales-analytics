"""
eda_analysis.py
---------------
Exploratory Data Analysis for e-commerce sales data.
Generates and saves all visualizations to visualizations/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from pathlib import Path

# ── Config ────────────────────────────────────────────────────────────────────
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "processed" / "ecommerce_cleaned.csv"
VIZ_DIR   = Path(__file__).resolve().parents[1] / "visualizations"
VIZ_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)
PALETTE = sns.color_palette("Set2", 8)


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, parse_dates=["OrderDate"])
    print(f"Dataset: {df.shape[0]} rows × {df.shape[1]} cols")
    return df


# ── 1. Monthly revenue trend ──────────────────────────────────────────────────
def plot_monthly_revenue(df: pd.DataFrame) -> None:
    monthly = df.groupby("Month")["TotalPrice"].sum().reset_index()
    month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    monthly["MonthLabel"] = monthly["Month"].apply(lambda x: month_labels[x-1])

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.fill_between(monthly["MonthLabel"], monthly["TotalPrice"], alpha=0.25, color="#4C72B0")
    ax.plot(monthly["MonthLabel"], monthly["TotalPrice"], marker="o", color="#4C72B0", linewidth=2.5)
    ax.set_title("Monthly Revenue Trend (2023)", fontsize=15, fontweight="bold")
    ax.set_xlabel("Month"); ax.set_ylabel("Total Revenue ($)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:,.0f}"))
    plt.tight_layout()
    fig.savefig(VIZ_DIR / "01_monthly_revenue.png", dpi=150)
    plt.close()
    print("Saved: 01_monthly_revenue.png")


# ── 2. Revenue by category ────────────────────────────────────────────────────
def plot_category_revenue(df: pd.DataFrame) -> None:
    cat_rev = df.groupby("Category")["TotalPrice"].sum().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(cat_rev.index, cat_rev.values, color=PALETTE, edgecolor="white")
    for bar, val in zip(bars, cat_rev.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2000,
                f"${val/1000:.0f}K", ha="center", fontsize=9, fontweight="bold")
    ax.set_title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
    ax.set_ylabel("Revenue ($)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    fig.savefig(VIZ_DIR / "02_category_revenue.png", dpi=150)
    plt.close()
    print("Saved: 02_category_revenue.png")


# ── 3. Orders by country ──────────────────────────────────────────────────────
def plot_country_orders(df: pd.DataFrame) -> None:
    country_data = df.groupby("Country").agg(
        Orders=("OrderID", "count"),
        Revenue=("TotalPrice", "sum")
    ).sort_values("Revenue", ascending=True)

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(country_data.index, country_data["Revenue"], color="#DD8452")
    for bar, val in zip(bars, country_data["Revenue"]):
        ax.text(val + 1000, bar.get_y() + bar.get_height()/2,
                f"${val/1000:.0f}K", va="center", fontsize=9)
    ax.set_title("Revenue by Country", fontsize=14, fontweight="bold")
    ax.set_xlabel("Total Revenue ($)")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    plt.tight_layout()
    fig.savefig(VIZ_DIR / "03_country_revenue.png", dpi=150)
    plt.close()
    print("Saved: 03_country_revenue.png")


# ── 4. Payment method distribution ───────────────────────────────────────────
def plot_payment_methods(df: pd.DataFrame) -> None:
    pm = df["PaymentMethod"].value_counts()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Pie
    ax1.pie(pm.values, labels=pm.index, autopct="%1.1f%%", colors=PALETTE,
            startangle=90, pctdistance=0.85)
    ax1.set_title("Payment Method Share", fontsize=13, fontweight="bold")

    # Revenue per method
    pm_rev = df.groupby("PaymentMethod")["TotalPrice"].sum().sort_values(ascending=False)
    ax2.bar(pm_rev.index, pm_rev.values, color=PALETTE[:len(pm_rev)])
    ax2.set_title("Revenue by Payment Method", fontsize=13, fontweight="bold")
    ax2.set_ylabel("Revenue ($)")
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
    plt.xticks(rotation=25, ha="right")

    plt.tight_layout()
    fig.savefig(VIZ_DIR / "04_payment_methods.png", dpi=150)
    plt.close()
    print("Saved: 04_payment_methods.png")


# ── 5. Discount impact on revenue ────────────────────────────────────────────
def plot_discount_impact(df: pd.DataFrame) -> None:
    disc = df.groupby("DiscountPct").agg(
        AvgOrderValue=("TotalPrice", "mean"),
        OrderCount=("OrderID", "count")
    ).reset_index()

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax2 = ax1.twinx()
    ax1.bar(disc["DiscountPct"].astype(str), disc["OrderCount"],
            color="#55A868", alpha=0.7, label="Order Count")
    ax2.plot(disc["DiscountPct"].astype(str), disc["AvgOrderValue"],
             color="#C44E52", marker="o", linewidth=2.5, label="Avg Order Value")

    ax1.set_xlabel("Discount %"); ax1.set_ylabel("Number of Orders", color="#55A868")
    ax2.set_ylabel("Avg Order Value ($)", color="#C44E52")
    ax1.set_title("Discount % Impact on Orders and Average Order Value", fontsize=13, fontweight="bold")
    fig.legend(loc="upper right", bbox_to_anchor=(0.88, 0.88))
    plt.tight_layout()
    fig.savefig(VIZ_DIR / "05_discount_impact.png", dpi=150)
    plt.close()
    print("Saved: 05_discount_impact.png")


# ── 6. Shipping status breakdown ─────────────────────────────────────────────
def plot_shipping_status(df: pd.DataFrame) -> None:
    status_colors = {
        "Delivered": "#2ecc71", "Shipped": "#3498db",
        "Processing": "#f39c12", "Returned": "#e74c3c", "Cancelled": "#95a5a6"
    }
    ss = df["ShippingStatus"].value_counts()
    colors = [status_colors.get(s, "#999") for s in ss.index]

    fig, ax = plt.subplots(figsize=(8, 5))
    wedges, texts, autotexts = ax.pie(ss.values, labels=ss.index, autopct="%1.1f%%",
                                      colors=colors, startangle=140, pctdistance=0.82)
    ax.set_title("Order Shipping Status Distribution", fontsize=13, fontweight="bold")
    plt.tight_layout()
    fig.savefig(VIZ_DIR / "06_shipping_status.png", dpi=150)
    plt.close()
    print("Saved: 06_shipping_status.png")


# ── 7. Top revenue band heatmap by category ───────────────────────────────────
def plot_heatmap(df: pd.DataFrame) -> None:
    pivot = df.pivot_table(values="TotalPrice", index="Category",
                           columns="MonthName", aggfunc="sum", fill_value=0)
    month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    pivot = pivot.reindex(columns=[m for m in month_order if m in pivot.columns])

    fig, ax = plt.subplots(figsize=(14, 6))
    sns.heatmap(pivot / 1000, annot=True, fmt=".0f", cmap="YlOrRd",
                linewidths=0.5, ax=ax, cbar_kws={"label": "Revenue ($K)"})
    ax.set_title("Revenue Heatmap: Category × Month ($K)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Month"); ax.set_ylabel("Category")
    plt.tight_layout()
    fig.savefig(VIZ_DIR / "07_category_month_heatmap.png", dpi=150)
    plt.close()
    print("Saved: 07_category_month_heatmap.png")


# ── 8. Customer rating distribution ──────────────────────────────────────────
def plot_ratings(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Overall distribution
    df["Rating"].value_counts().sort_index().plot(
        kind="bar", ax=axes[0], color="#4C72B0", edgecolor="white"
    )
    axes[0].set_title("Overall Rating Distribution", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Rating (Stars)"); axes[0].set_ylabel("Count")
    axes[0].tick_params(axis="x", rotation=0)

    # Avg rating per category
    avg_rating = df.groupby("Category")["Rating"].mean().sort_values(ascending=False)
    axes[1].barh(avg_rating.index, avg_rating.values,
                 color=sns.color_palette("RdYlGn", len(avg_rating)))
    axes[1].set_xlim(1, 5)
    axes[1].set_title("Avg Rating by Category", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Avg Rating")
    for i, v in enumerate(avg_rating.values):
        axes[1].text(v + 0.02, i, f"{v:.2f}", va="center", fontsize=9)

    plt.tight_layout()
    fig.savefig(VIZ_DIR / "08_ratings.png", dpi=150)
    plt.close()
    print("Saved: 08_ratings.png")


if __name__ == "__main__":
    df = load()
    print("\n=== Summary Statistics ===")
    print(df[["UnitPrice", "Quantity", "TotalPrice", "DiscountPct", "Rating"]].describe().round(2))

    print(f"\nTotal Revenue: ${df['TotalPrice'].sum():,.2f}")
    print(f"Avg Order Value: ${df['TotalPrice'].mean():,.2f}")
    print(f"Top Category: {df.groupby('Category')['TotalPrice'].sum().idxmax()}")
    print(f"Top Country: {df.groupby('Country')['TotalPrice'].sum().idxmax()}")

    plot_monthly_revenue(df)
    plot_category_revenue(df)
    plot_country_orders(df)
    plot_payment_methods(df)
    plot_discount_impact(df)
    plot_shipping_status(df)
    plot_heatmap(df)
    plot_ratings(df)
    print("\nAll visualizations saved to visualizations/")
