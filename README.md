# 📊 Laptop Market Intelligence

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A data-science portfolio project that generates a realistic synthetic laptop dataset and performs exploratory data analysis with publication-quality visualizations.

---

## 🎯 Project Overview

This project demonstrates a complete **data pipeline** — from synthetic data generation with realistic statistical correlations to visual analysis that uncovers pricing patterns across laptop brands and hardware configurations.

### Key Findings

| Insight | Detail |
|---|---|
| 🏷️ **Brand Premium** | Apple laptops average **~$1,210**, while Dell, HP, and Asus cluster around **$850** |
| 💾 **RAM is King** | RAM_GB has the **strongest price correlation** (r = 0.61) |
| 🎮 **GPU Bump** | GPU-equipped laptops command a **$150–300 premium** with a higher median price |
| ⚖️ **Weight Penalty** | Lighter laptops tend to be more expensive — a real-world premium for portability |

---

## 📸 Visualizations

<p align="center">
  <img src="output/chart_correlation_heatmap.png" width="48%" alt="Correlation Heatmap" />
  <img src="output/chart_avg_price_by_brand.png" width="48%" alt="Average Price by Brand" />
</p>
<p align="center">
  <img src="output/chart_gpu_price_boxplot.png" width="48%" alt="GPU Price Distribution" />
</p>

---

## 🗂️ Project Structure

```
Laptop-Market-Intelligence/
├── generate_data.py          # Synthetic dataset generator (500 rows)
├── analysis.py               # EDA & visualization script
├── laptop_prices.csv          # Generated dataset (gitignored — regenerate locally)
├── output/                    # Generated chart images
│   ├── chart_correlation_heatmap.png
│   ├── chart_avg_price_by_brand.png
│   └── chart_gpu_price_boxplot.png
├── requirements.txt           # Python dependencies
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Contribution guidelines
└── README.md                  # You are here
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ayaananildutt/Laptop-Market-Intelligence.git
   cd Laptop-Market-Intelligence
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

**Step 1 — Generate the dataset**
```bash
python generate_data.py
```
This creates `laptop_prices.csv` with 500 synthetic laptop entries. Prices are realistically correlated with RAM, GPU, brand, storage, and weight.

**Step 2 — Run the analysis**
```bash
python analysis.py
```
This produces three charts saved to the `output/` directory:
- `chart_correlation_heatmap.png` — correlation matrix of all numerical features
- `chart_avg_price_by_brand.png` — average price comparison across brands
- `chart_gpu_price_boxplot.png` — price distribution split by GPU presence

---

## 🔧 Dataset Schema

| Column | Type | Values | Price Effect |
|---|---|---|---|
| `Brand` | string | Dell, HP, Apple, Asus | Apple +$350 premium |
| `RAM_GB` | int | 8, 16, 32 | ~$15 per GB |
| `Storage_GB` | int | 256, 512, 1024 | ~$0.10 per GB |
| `Has_GPU` | bool | True / False | +$150–300 |
| `Weight_kg` | float | 1.0 – 3.0 | Lighter = premium |
| `Price_USD` | float | ~$500 – $1,700 | Computed target |

---

## 🛠️ Built With

- **[Python](https://www.python.org/)** — core language
- **[NumPy](https://numpy.org/)** — numerical computation & random data generation
- **[pandas](https://pandas.pydata.org/)** — data manipulation & CSV I/O
- **[Matplotlib](https://matplotlib.org/)** — base plotting library
- **[seaborn](https://seaborn.pydata.org/)** — statistical visualization

---

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 👤 Author

**Ayaan Anildutt**
AI & Data Science student at Rajagiri School of Engineering and Technology

GitHub: [@ayaananildutt](https://github.com/ayaananildutt)
