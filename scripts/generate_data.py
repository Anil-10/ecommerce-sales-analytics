"""
generate_data.py
----------------
Generates a realistic synthetic e-commerce sales dataset.
Saves raw CSV to data/raw/ecommerce_orders.csv
"""

import numpy as np
import pandas as pd
from pathlib import Path

np.random.seed(42)
N_ORDERS = 10000

CATEGORIES = ["Electronics", "Clothing", "Home & Garden", "Sports", "Books", "Toys", "Beauty", "Food & Grocery"]
CATEGORY_WEIGHTS = [0.20, 0.18, 0.15, 0.12, 0.10, 0.10, 0.08, 0.07]

COUNTRIES = ["USA", "UK", "Germany", "France", "India", "Canada", "Australia", "Brazil"]
COUNTRY_WEIGHTS = [0.30, 0.15, 0.12, 0.10, 0.12, 0.08, 0.07, 0.06]

PAYMENT_METHODS = ["Credit Card", "Debit Card", "PayPal", "UPI", "Net Banking", "COD"]
PAYMENT_WEIGHTS = [0.35, 0.20, 0.20, 0.10, 0.08, 0.07]

SHIPPING_STATUS = ["Delivered", "Shipped", "Processing", "Returned", "Cancelled"]
SHIPPING_WEIGHTS = [0.70, 0.12, 0.06, 0.07, 0.05]


def generate_orders(n: int) -> pd.DataFrame:
    # ── Order identifiers ─────────────────────────────────────────────────────
    order_ids = [f"ORD-{str(i+1).zfill(6)}" for i in range(n)]
    customer_ids = [f"CUST-{np.random.randint(1000, 9999)}" for _ in range(n)]

    # ── Dates: Jan 2023 – Dec 2023 ────────────────────────────────────────────
    start = pd.Timestamp("2023-01-01")
    end   = pd.Timestamp("2023-12-31")
    date_range = pd.date_range(start, end, freq="D")
    order_dates = np.random.choice(date_range, n)

    # ── Product info ──────────────────────────────────────────────────────────
    categories = np.random.choice(CATEGORIES, n, p=CATEGORY_WEIGHTS)

    # Base price by category
    base_price_map = {
        "Electronics": (50, 1500), "Clothing": (15, 200), "Home & Garden": (20, 400),
        "Sports": (20, 300), "Books": (5, 60), "Toys": (10, 150),
        "Beauty": (8, 120), "Food & Grocery": (5, 80),
    }
    unit_prices = np.array([
        round(np.random.uniform(*base_price_map[c]), 2) for c in categories
    ])

    quantities = np.random.choice([1, 2, 3, 4, 5], n, p=[0.50, 0.25, 0.13, 0.07, 0.05])

    # ── Discounts (some orders get promotions) ────────────────────────────────
    discount_pct = np.random.choice([0, 5, 10, 15, 20, 25, 30], n,
                                    p=[0.40, 0.15, 0.15, 0.10, 0.10, 0.05, 0.05])
    discount_amount = np.round(unit_prices * quantities * discount_pct / 100, 2)
    total_price = np.round(unit_prices * quantities - discount_amount, 2)

    # ── Other features ────────────────────────────────────────────────────────
    countries        = np.random.choice(COUNTRIES, n, p=COUNTRY_WEIGHTS)
    payment_methods  = np.random.choice(PAYMENT_METHODS, n, p=PAYMENT_WEIGHTS)
    shipping_status  = np.random.choice(SHIPPING_STATUS, n, p=SHIPPING_WEIGHTS)
    ratings          = np.random.choice([1, 2, 3, 4, 5], n, p=[0.05, 0.07, 0.15, 0.38, 0.35])

    # Inject ~2% missing values to simulate real-world data
    missing_mask = np.random.random(n) < 0.02
    ratings = ratings.astype(float)
    ratings[missing_mask] = np.nan

    df = pd.DataFrame({
        "OrderID":        order_ids,
        "CustomerID":     customer_ids,
        "OrderDate":      pd.DatetimeIndex(order_dates).strftime("%Y-%m-%d"),
        "Category":       categories,
        "UnitPrice":      unit_prices,
        "Quantity":       quantities,
        "DiscountPct":    discount_pct,
        "DiscountAmount": discount_amount,
        "TotalPrice":     total_price,
        "Country":        countries,
        "PaymentMethod":  payment_methods,
        "ShippingStatus": shipping_status,
        "Rating":         ratings,
    })

    return df


if __name__ == "__main__":
    out_path = Path(__file__).resolve().parents[1] / "data" / "raw" / "ecommerce_orders.csv"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df = generate_orders(N_ORDERS)
    df.to_csv(out_path, index=False)
    print(f"Dataset saved: {out_path}  |  Rows: {len(df)}")
    print(df.head(3).to_string())
