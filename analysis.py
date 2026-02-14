"""
Laptop Market Intelligence — Analysis & Visualization
======================================================
Loads laptop_prices.csv and produces three publication-quality charts:
  1. Correlation Heatmap
  2. Average Price by Brand (Bar Chart)
  3. Price Distribution: GPU vs No GPU (Box Plot)
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Setup ──────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", font_scale=1.15)
PALETTE = "coolwarm"
OUTPUT_DIR = "output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv("laptop_prices.csv")
print(f"📂 Loaded dataset: {df.shape[0]} rows × {df.shape[1]} columns\n")

# ═══════════════════════════════════════════════════════════════
# 1. CORRELATION HEATMAP
# ═══════════════════════════════════════════════════════════════
# Select only numerical columns for the correlation matrix
numerical_cols = df.select_dtypes(include="number")
corr = numerical_cols.corr()

fig1, ax1 = plt.subplots(figsize=(8, 6))
sns.heatmap(
    corr,
    annot=True,
    fmt=".2f",
    cmap=PALETTE,
    linewidths=0.8,
    square=True,
    cbar_kws={"shrink": 0.8},
    ax=ax1,
)
ax1.set_title("Correlation Heatmap — Numerical Features", fontsize=14, fontweight="bold")
fig1.tight_layout()
fig1.savefig(os.path.join(OUTPUT_DIR, "chart_correlation_heatmap.png"), dpi=150)
print(f"✅ Saved: {OUTPUT_DIR}/chart_correlation_heatmap.png")

# ═══════════════════════════════════════════════════════════════
# 2. AVERAGE PRICE BY BRAND (BAR CHART)
# ═══════════════════════════════════════════════════════════════
brand_avg = df.groupby("Brand")["Price_USD"].mean().sort_values(ascending=False)

fig2, ax2 = plt.subplots(figsize=(8, 5))
sns.barplot(
    x=brand_avg.index,
    y=brand_avg.values,
    palette="viridis",
    edgecolor="black",
    ax=ax2,
)
ax2.set_title("Average Laptop Price by Brand", fontsize=14, fontweight="bold")
ax2.set_xlabel("Brand", fontsize=12)
ax2.set_ylabel("Average Price (USD)", fontsize=12)

# Add value labels on each bar
for i, (brand, val) in enumerate(brand_avg.items()):
    ax2.text(i, val + 8, f"${val:,.0f}", ha="center", fontsize=11, fontweight="bold")

fig2.tight_layout()
fig2.savefig(os.path.join(OUTPUT_DIR, "chart_avg_price_by_brand.png"), dpi=150)
print(f"✅ Saved: {OUTPUT_DIR}/chart_avg_price_by_brand.png")

# ═══════════════════════════════════════════════════════════════
# 3. PRICE DISTRIBUTION — GPU vs NO GPU (BOX PLOT)
# ═══════════════════════════════════════════════════════════════
fig3, ax3 = plt.subplots(figsize=(8, 5))
sns.boxplot(
    data=df,
    x="Has_GPU",
    y="Price_USD",
    palette=["#6baed6", "#fd8d3c"],
    width=0.5,
    ax=ax3,
)
ax3.set_title("Price Distribution: GPU vs No GPU", fontsize=14, fontweight="bold")
ax3.set_xlabel("Has GPU", fontsize=12)
ax3.set_ylabel("Price (USD)", fontsize=12)
ax3.set_xticklabels(["No GPU", "Has GPU"])

fig3.tight_layout()
fig3.savefig(os.path.join(OUTPUT_DIR, "chart_gpu_price_boxplot.png"), dpi=150)
print(f"✅ Saved: {OUTPUT_DIR}/chart_gpu_price_boxplot.png")

# ── Summary ────────────────────────────────────────────────────
print("\n🎉 All 3 charts generated successfully!")
print(f"   • {OUTPUT_DIR}/chart_correlation_heatmap.png")
print(f"   • {OUTPUT_DIR}/chart_avg_price_by_brand.png")
print(f"   • {OUTPUT_DIR}/chart_gpu_price_boxplot.png")
