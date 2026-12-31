"""Online Store Sales Analysis: NumPy -> Pandas -> SQL -> Matplotlib"""
import sqlite3
import matplotlib
matplotlib.use("Agg")  # save charts as files
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PRICES = {"Laptop": 45000, "Phone": 18000, "Monitor": 9000,
          "Headphones": 2000, "Keyboard": 1200, "Mouse": 600}


def make_data(n=500):
    """Step 1: create fake orders with some blanks and duplicates."""
    rng = np.random.default_rng(42)
    df = pd.DataFrame({
        "order_id": np.arange(1, n + 1),
        "date": rng.choice(pd.date_range("2026-01-01", "2026-12-31"), n),
        "city": rng.choice(["Bengaluru", "Mumbai", "Delhi", "Chennai"], n),
        "product": rng.choice(list(PRICES), n),
        "quantity": rng.integers(1, 6, n).astype(float),
    })
    df["price"] = df["product"].map(PRICES)
    df.loc[rng.choice(n, 15, replace=False), "quantity"] = np.nan
    return pd.concat([df, df.sample(10, random_state=1)], ignore_index=True)


def clean_data(df):
    """Step 2: remove duplicates, fill blanks, add revenue."""
    df = df.drop_duplicates().copy()
    df["quantity"] = df["quantity"].fillna(df["quantity"].median()).astype(int)
    df["revenue"] = df["quantity"] * df["price"]
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    return df


QUERIES = {
    "city": """SELECT city, SUM(revenue) AS revenue FROM orders
               GROUP BY city ORDER BY revenue DESC""",
    "product": """SELECT product, SUM(revenue) AS revenue FROM orders
                  GROUP BY product ORDER BY revenue DESC LIMIT 5""",
    "month": """SELECT strftime('%m', date) AS month, SUM(revenue) AS revenue
                FROM orders GROUP BY month ORDER BY month""",
}


def save_chart(name, title):
    plt.title(title)
    plt.tight_layout()
    plt.savefig(f"charts/{name}.png")
    plt.close()


def main():
    raw = make_data()
    raw.to_csv("data/raw_orders.csv", index=False)
    df = clean_data(raw)
    df.to_csv("data/clean_orders.csv", index=False)

    # Step 3: SQL
    conn = sqlite3.connect("data/sales.db")
    df.to_sql("orders", conn, if_exists="replace", index=False)
    results = {k: pd.read_sql(q, conn) for k, q in QUERIES.items()}
    conn.close()
    for name, table in results.items():
        print(f"\nRevenue by {name}\n{table.to_string(index=False)}")

    # Step 4: charts
    m, c, p = results["month"], results["city"], results["product"]
    plt.plot(m["month"], m["revenue"], marker="o")
    plt.xlabel("Month (2026)")
    plt.ylabel("Revenue (Rs)")
    save_chart("monthly_sales", "Monthly Sales")
    plt.bar(c["city"], c["revenue"])
    plt.ylabel("Revenue (Rs)")
    save_chart("city_sales", "Revenue by City")
    plt.pie(p["revenue"], labels=p["product"], autopct="%1.1f%%")
    save_chart("top_products", "Share Among Top 5 Products")


if __name__ == "__main__":
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    os.makedirs("data", exist_ok=True)
    os.makedirs("charts", exist_ok=True)
    main()
