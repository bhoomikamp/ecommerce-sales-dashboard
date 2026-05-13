"""
E-Commerce Sales Performance Analysis
======================================
Author  : Rahul Sharma
Tools   : Python (Pandas, NumPy, Matplotlib, Seaborn)
Dataset : data/ecommerce_sales.csv (5,000 orders | Jan 2023 – Dec 2024)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")

# ── Style ────────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({"figure.dpi": 130, "font.family": "DejaVu Sans"})
COLORS = ["#1F4E79", "#2E86AB", "#A23B72", "#F18F01", "#C73E1D"]

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "../assets")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════
# 1. LOAD & CLEAN
# ═══════════════════════════════════════════════════════════════════════════
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "../data/ecommerce_sales.csv"),
                 parse_dates=["order_date"])

print("=" * 60)
print("  E-COMMERCE SALES ANALYSIS — DATA OVERVIEW")
print("=" * 60)
print(f"  Rows        : {len(df):,}")
print(f"  Columns     : {df.shape[1]}")
print(f"  Date Range  : {df['order_date'].min().date()} → {df['order_date'].max().date()}")
print(f"  Null Values : {df.isnull().sum().sum()}")
print(f"  Duplicates  : {df.duplicated().sum()}")

# Feature Engineering
df["year"]       = df["order_date"].dt.year
df["month"]      = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.strftime("%b")
df["quarter"]    = df["order_date"].dt.to_period("Q").astype(str)
df["year_month"] = df["order_date"].dt.to_period("M").astype(str)

# Only delivered orders count as actual revenue
df_delivered = df[df["order_status"] == "Delivered"].copy()

# ═══════════════════════════════════════════════════════════════════════════
# 2. KEY KPIs
# ═══════════════════════════════════════════════════════════════════════════
total_revenue    = df_delivered["revenue"].sum()
total_orders     = len(df)
delivered_orders = len(df_delivered)
avg_order_value  = df_delivered["revenue"].mean()
total_units      = df_delivered["quantity"].sum()
return_rate      = len(df[df["order_status"] == "Returned"]) / total_orders * 100
cancel_rate      = len(df[df["order_status"] == "Cancelled"]) / total_orders * 100

print("\n" + "=" * 60)
print("  KEY PERFORMANCE INDICATORS")
print("=" * 60)
print(f"  Total Revenue        : ₹{total_revenue:,.0f}")
print(f"  Total Orders         : {total_orders:,}")
print(f"  Delivered Orders     : {delivered_orders:,}")
print(f"  Avg Order Value      : ₹{avg_order_value:,.0f}")
print(f"  Total Units Sold     : {total_units:,}")
print(f"  Return Rate          : {return_rate:.1f}%")
print(f"  Cancellation Rate    : {cancel_rate:.1f}%")

# ═══════════════════════════════════════════════════════════════════════════
# 3. REVENUE BY CATEGORY
# ═══════════════════════════════════════════════════════════════════════════
cat_rev = (df_delivered.groupby("category")["revenue"]
           .sum().sort_values(ascending=False).reset_index())
cat_rev["revenue_pct"] = cat_rev["revenue"] / cat_rev["revenue"].sum() * 100

print("\n" + "=" * 60)
print("  REVENUE BY CATEGORY")
print("=" * 60)
for _, row in cat_rev.iterrows():
    print(f"  {row['category']:<20} ₹{row['revenue']:>12,.0f}  ({row['revenue_pct']:.1f}%)")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Revenue by Category", fontsize=14, fontweight="bold", color="#1F4E79")

axes[0].bar(cat_rev["category"], cat_rev["revenue"] / 1e6, color=COLORS, edgecolor="white")
axes[0].set_title("Total Revenue (₹ Millions)", fontsize=11)
axes[0].set_xlabel("Category")
axes[0].set_ylabel("Revenue (₹ Millions)")
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.1f}M"))
for i, v in enumerate(cat_rev["revenue"] / 1e6):
    axes[0].text(i, v + 0.3, f"₹{v:.1f}M", ha="center", fontsize=9, color="#333")

wedges, texts, autotexts = axes[1].pie(
    cat_rev["revenue"], labels=cat_rev["category"], autopct="%1.1f%%",
    colors=COLORS, startangle=140, pctdistance=0.82,
    wedgeprops={"edgecolor": "white", "linewidth": 2}
)
axes[1].set_title("Revenue Share (%)", fontsize=11)

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_revenue_by_category.png", bbox_inches="tight")
plt.close()
print("\n  [Saved] 01_revenue_by_category.png")

# ═══════════════════════════════════════════════════════════════════════════
# 4. MONTHLY REVENUE TREND
# ═══════════════════════════════════════════════════════════════════════════
monthly = (df_delivered.groupby(["year", "month", "month_name"])["revenue"]
           .sum().reset_index().sort_values(["year", "month"]))
monthly["label"] = monthly["month_name"] + " " + monthly["year"].astype(str)

fig, ax = plt.subplots(figsize=(14, 5))
for yr, grp in monthly.groupby("year"):
    ax.plot(grp["label"], grp["revenue"] / 1e6,
            marker="o", linewidth=2.5, label=str(yr),
            color=COLORS[0] if yr == 2023 else COLORS[1])
    for _, row in grp.iterrows():
        ax.annotate(f"₹{row['revenue']/1e6:.1f}M",
                    (row["label"], row["revenue"] / 1e6),
                    textcoords="offset points", xytext=(0, 8),
                    ha="center", fontsize=7.5, color="#555")

ax.set_title("Monthly Revenue Trend (2023 vs 2024)", fontsize=13, fontweight="bold", color="#1F4E79")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (₹ Millions)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.1f}M"))
ax.legend(title="Year")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_monthly_revenue_trend.png", bbox_inches="tight")
plt.close()
print("  [Saved] 02_monthly_revenue_trend.png")

# ═══════════════════════════════════════════════════════════════════════════
# 5. REVENUE BY REGION
# ═══════════════════════════════════════════════════════════════════════════
region_rev = (df_delivered.groupby("region")
              .agg(revenue=("revenue","sum"), orders=("order_id","count"))
              .sort_values("revenue", ascending=False).reset_index())

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Regional Performance", fontsize=14, fontweight="bold", color="#1F4E79")

axes[0].barh(region_rev["region"], region_rev["revenue"] / 1e6, color=COLORS, edgecolor="white")
axes[0].set_title("Revenue by Region (₹ Millions)")
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
for i, v in enumerate(region_rev["revenue"] / 1e6):
    axes[0].text(v + 0.2, i, f"₹{v:.1f}M", va="center", fontsize=9)

axes[1].bar(region_rev["region"], region_rev["orders"], color=COLORS, edgecolor="white")
axes[1].set_title("Order Count by Region")
axes[1].set_ylabel("Number of Orders")
for i, v in enumerate(region_rev["orders"]):
    axes[1].text(i, v + 5, str(v), ha="center", fontsize=9, color="#333")

plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_regional_performance.png", bbox_inches="tight")
plt.close()
print("  [Saved] 03_regional_performance.png")

# ═══════════════════════════════════════════════════════════════════════════
# 6. TOP 10 PRODUCTS
# ═══════════════════════════════════════════════════════════════════════════
top_products = (df_delivered.groupby("product")["revenue"]
                .sum().sort_values(ascending=False).head(10).reset_index())

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(top_products["product"][::-1], top_products["revenue"][::-1] / 1e6,
               color=sns.color_palette("Blues_d", 10), edgecolor="white")
ax.set_title("Top 10 Products by Revenue", fontsize=13, fontweight="bold", color="#1F4E79")
ax.set_xlabel("Revenue (₹ Millions)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
for bar, val in zip(bars, top_products["revenue"][::-1] / 1e6):
    ax.text(val + 0.3, bar.get_y() + bar.get_height() / 2,
            f"₹{val:.1f}M", va="center", fontsize=9)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_top10_products.png", bbox_inches="tight")
plt.close()
print("  [Saved] 04_top10_products.png")

# ═══════════════════════════════════════════════════════════════════════════
# 7. ORDER STATUS DISTRIBUTION
# ═══════════════════════════════════════════════════════════════════════════
status_counts = df["order_status"].value_counts().reset_index()
status_counts.columns = ["status", "count"]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(status_counts["status"], status_counts["count"],
              color=["#2E86AB", "#C73E1D", "#F18F01", "#A8DADC"], edgecolor="white", width=0.5)
ax.set_title("Order Status Distribution", fontsize=13, fontweight="bold", color="#1F4E79")
ax.set_ylabel("Number of Orders")
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 10,
            f"{bar.get_height():,}", ha="center", fontsize=10)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/05_order_status.png", bbox_inches="tight")
plt.close()
print("  [Saved] 05_order_status.png")

# ═══════════════════════════════════════════════════════════════════════════
# 8. PAYMENT METHOD ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════
pay = df_delivered.groupby("payment_method")["revenue"].sum().sort_values(ascending=False).reset_index()

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(pay["payment_method"], pay["revenue"] / 1e6,
       color=sns.color_palette("Set2", len(pay)), edgecolor="white")
ax.set_title("Revenue by Payment Method", fontsize=13, fontweight="bold", color="#1F4E79")
ax.set_ylabel("Revenue (₹ Millions)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
for i, v in enumerate(pay["revenue"] / 1e6):
    ax.text(i, v + 0.3, f"₹{v:.1f}M", ha="center", fontsize=9)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/06_payment_method.png", bbox_inches="tight")
plt.close()
print("  [Saved] 06_payment_method.png")

# ═══════════════════════════════════════════════════════════════════════════
# 9. HEATMAP — CATEGORY vs REGION
# ═══════════════════════════════════════════════════════════════════════════
pivot = df_delivered.pivot_table(values="revenue", index="category",
                                  columns="region", aggfunc="sum") / 1e6

fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(pivot, annot=True, fmt=".1f", cmap="Blues",
            linewidths=0.5, ax=ax, cbar_kws={"label": "Revenue (₹ Millions)"})
ax.set_title("Revenue Heatmap: Category × Region (₹ Millions)",
             fontsize=13, fontweight="bold", color="#1F4E79")
ax.set_xlabel("Region"); ax.set_ylabel("Category")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/07_heatmap_category_region.png", bbox_inches="tight")
plt.close()
print("  [Saved] 07_heatmap_category_region.png")

# ═══════════════════════════════════════════════════════════════════════════
# 10. QUARTERLY REVENUE COMPARISON
# ═══════════════════════════════════════════════════════════════════════════
quarterly = (df_delivered.groupby("quarter")["revenue"]
             .sum().reset_index().sort_values("quarter"))

fig, ax = plt.subplots(figsize=(12, 5))
bar_colors = [COLORS[0] if "2023" in q else COLORS[1] for q in quarterly["quarter"]]
bars = ax.bar(quarterly["quarter"], quarterly["revenue"] / 1e6,
              color=bar_colors, edgecolor="white", width=0.6)
ax.set_title("Quarterly Revenue Comparison (2023 vs 2024)", fontsize=13, fontweight="bold", color="#1F4E79")
ax.set_ylabel("Revenue (₹ Millions)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}M"))
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
            f"₹{bar.get_height():.1f}M", ha="center", fontsize=9)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=COLORS[0], label="2023"), Patch(color=COLORS[1], label="2024")])
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/08_quarterly_revenue.png", bbox_inches="tight")
plt.close()
print("  [Saved] 08_quarterly_revenue.png")

# ═══════════════════════════════════════════════════════════════════════════
# 11. DISCOUNT IMPACT ON REVENUE
# ═══════════════════════════════════════════════════════════════════════════
disc_rev = (df_delivered.groupby("discount_pct")
            .agg(avg_revenue=("revenue","mean"), orders=("order_id","count"))
            .reset_index())

fig, ax1 = plt.subplots(figsize=(10, 5))
ax2 = ax1.twinx()
ax1.bar(disc_rev["discount_pct"].astype(str), disc_rev["orders"],
        color="#D6E4F0", edgecolor="#1F4E79", width=0.5, label="Order Count")
ax2.plot(disc_rev["discount_pct"].astype(str), disc_rev["avg_revenue"],
         marker="o", color="#C73E1D", linewidth=2.5, label="Avg Revenue (₹)")
ax1.set_title("Discount % vs Order Volume & Avg Revenue", fontsize=13, fontweight="bold", color="#1F4E79")
ax1.set_xlabel("Discount %"); ax1.set_ylabel("Order Count"); ax2.set_ylabel("Avg Revenue (₹)")
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper right")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/09_discount_impact.png", bbox_inches="tight")
plt.close()
print("  [Saved] 09_discount_impact.png")

print("\n" + "=" * 60)
print("  ANALYSIS COMPLETE — All charts saved to /assets/")
print("=" * 60)
