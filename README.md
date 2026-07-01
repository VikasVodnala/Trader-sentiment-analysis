# Trader Performance & Bitcoin Sentiment Analysis

This repository explores the relationship between trading performance (Closed PnL, win rates, trade sizes) and market sentiment (Bitcoin Fear & Greed Index). Using trade execution data of 32 traders on the Hyperliquid perpetual contract exchange, we analyze their trading patterns across five distinct sentiment regimes (`Extreme Fear`, `Fear`, `Neutral`, `Greed`, `Extreme Greed`).

---

## 📁 Repository Structure

```text
├── data/
│   ├── hyperliquid_trader_data.csv   # Historical trade logs for 32 accounts
│   ├── bitcoin_sentiment_data.csv    # Daily Fear & Greed index scores
│   └── README.md                     # Data schemas and column descriptions
├── src/
│   ├── data_loader.py                # Loads, cleans, and merges datasets
│   ├── analyzer.py                   # Calculates performance metrics & cohorts
│   └── plotter.py                    # Generates and saves high-quality charts
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb   # Individual dataset exploration
│   └── 02_sentiment_performance_analysis.ipynb # Core sentiment-performance analysis
├── reports/
│   ├── images/                       # Generated charts and visualizations
│   │   ├── 01_sentiment_over_time.png
│   │   ├── 02_performance_by_sentiment.png
│   │   ├── 03_long_short_ratio.png
│   │   ├── 04_cohort_analysis.png
│   │   └── 05_archetype_case_studies.png
│   └── insights_report.md            # Comprehensive research report & strategies
├── requirements.txt                  # Python dependencies
└── README.md                         # Main documentation (this file)
```

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.8+ installed. You can check your version using:
```bash
python --version
```

### 2. Install Dependencies
Clone this repository, navigate to the folder, and run:
```bash
pip install -r requirements.txt
```

---

## 💻 Running the Analysis

You can execute the source scripts individually:

1. **Test Data Loading & Merging:**
   ```bash
   python src/data_loader.py
   ```
2. **Run Statistical Analysis:**
   ```bash
   python src/analyzer.py
   ```
3. **Regenerate Visualizations:**
   ```bash
   python src/plotter.py
   ```
   *Note: Visualizations will be saved inside the `reports/images/` directory.*

Alternatively, launch Jupyter Notebook to run step-by-step:
```bash
jupyter notebook
```
Open files in the `notebooks/` folder to explore the interactive analysis.

---

## 📊 Key Findings Summary

1. **The Contrarian Shift:** Hyperliquid traders show strong contrarian habits. They buy more during fear (Long/Short ratio = **1.26x**) and flip to shorting during greed (Long/Short ratio = **0.88x**). This shift is highly statistically significant ($p < 0.01$).
2. **Defensive Scaling:** Traders dial back position sizes and trading frequency as the market enters greed zones. Average trade size drops by **60%** from $7,816 in Fear to $3,112 in Extreme Greed.
3. **Trader Cohorts:**
   - **Smart Money (Elite):** 6 accounts making > $500,000.
   - **Consistent/Profitable:** 23 accounts making between $0 and $500,000.
   - **Unprofitable/Novice:** Only 3 accounts finished net negative.
4. **Three Trader Archetypes Profiles:**
   - *The Contrarian Smart Money* (`0xb1231a4a`): Pivot to heavy shorting in extreme greed to secure $1.10M in profits.
   - *The Selective Accumulator* (`0xbaaaf657`): Conservatively trades ONLY during Fear and Neutral regimes, locking in a near-100% win rate.
   - *The Stubborn Short-Seller* (`0x8170715b`): Holds rigid short biases and loses $360k during Greed bull runs.

*Read the full details, quantitative statistics, and actionable sentiment-filtered trading strategies in the [insights_report.md](reports/insights_report.md).*
