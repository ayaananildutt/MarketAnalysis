"""
Laptop Market Intelligence — Synthetic Data Generator
=====================================================
Generates a realistic dataset of 500 laptop listings with
price correlated to hardware specifications.
"""

import numpy as np
import pandas as pd

# ── Configuration ──────────────────────────────────────────────
np.random.seed(42)
NUM_ROWS = 500

BRANDS = ["Dell", "HP", "Apple", "Asus"]
RAM_OPTIONS = [8, 16, 32]
STORAGE_OPTIONS = [256, 512, 1024]

# Brand premiums (Apple commands a significant premium)
BRAND_PREMIUM = {"Dell": 0, "HP": 20, "Apple": 350, "Asus": -10}

# ── Generate Features ──────────────────────────────────────────
brands = np.random.choice(BRANDS, size=NUM_ROWS)
ram = np.random.choice(RAM_OPTIONS, size=NUM_ROWS)
storage = np.random.choice(STORAGE_OPTIONS, size=NUM_ROWS)
has_gpu = np.random.choice([True, False], size=NUM_ROWS, p=[0.4, 0.6])

# Weight: lighter laptops tend to be more premium
# GPU laptops tend to be heavier
weight = np.round(
    np.where(
        has_gpu,
        np.random.uniform(1.8, 3.0, size=NUM_ROWS),   # GPU → heavier
        np.random.uniform(1.0, 2.2, size=NUM_ROWS),    # No GPU → lighter
    ),
    2,
)

# ── Compute Realistic Price ────────────────────────────────────
# Base price + contributions from each feature + noise
base_price = 400

price = (
    base_price
    + np.array([BRAND_PREMIUM[b] for b in brands])      # brand effect
    + ram * 15                                            # ~$15 per GB of RAM
    + storage * 0.10                                      # ~$0.10 per GB storage
    + has_gpu.astype(int) * np.random.uniform(150, 300, size=NUM_ROWS)  # GPU premium
    + (3.0 - weight) * 40                                 # lighter = more premium
    + np.random.normal(0, 35, size=NUM_ROWS)              # random noise
)

price = np.round(np.clip(price, 300, 3500), 2)

# ── Assemble DataFrame & Save ──────────────────────────────────
df = pd.DataFrame(
    {
        "Brand": brands,
        "RAM_GB": ram,
        "Storage_GB": storage,
        "Has_GPU": has_gpu,
        "Weight_kg": weight,
        "Price_USD": price,
    }
)

output_path = "laptop_prices.csv"
df.to_csv(output_path, index=False)

print(f"✅ Dataset generated: {output_path}")
print(f"   Rows : {len(df)}")
print(f"   Cols : {list(df.columns)}")
print(f"\n📊 Price summary:\n{df['Price_USD'].describe().round(2)}")
print(f"\n🏷️  Sample rows:\n{df.head()}")
