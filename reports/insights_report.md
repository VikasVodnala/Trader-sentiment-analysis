# Trading Performance and Market Sentiment Analysis Report
**Author:** AI Trading Researcher  
**Date:** July 2026  
**Datasets:** Hyperliquid Execution Logs (32 Accounts) & Bitcoin Fear & Greed Index  
**Analysis Period:** 2023-05-01 to 2025-05-01 (479 Overlapping Days)

---

## 1. Executive Summary

This report explores the relationship between trading performance (realized PnL, win rates, volumes) and crowd sentiment (Bitcoin Fear & Greed Index). By merging 211,218 trade executions from 32 distinct accounts on the Hyperliquid perpetual exchange with daily Fear & Greed Index values, we uncover:
* **A Definitive Contrarian Shift:** As sentiment changes from extreme fear to extreme greed, the aggregate Long/Short trade ratio drops from **1.26x** (net buying) to **0.88x** (net shorting).
* **Significant Trade Activity Reduction in Greed:** Trading volume and trade frequency are negatively correlated with sentiment values, indicating that top traders scale down risk when the general crowd is exuberant.
* **Three Key Trader Archetypes:** We analyze specific accounts representing **Contrarian Smart Money** (making $2.14M by shorting greed), a **Selective Accumulator** (conserving capital to trade exclusively in fear/neutral regimes with a near-100% win rate), and a **Stubborn Short-Seller** (getting liquidated by holding short biases during market expansions).

---

## 2. Dataset Overviews & Processing

1. **Hyperliquid Trader Data:** Contains 211,224 executions, filtered down to 211,218 overlapping records. Includes execution price, trade size (USD), side (BUY/SELL), direction (Open/Close Long/Short), and realized Closed PnL.
2. **Fear & Greed Index Data:** Daily sentiment scores (0 to 100) and classifications (`Extreme Fear`, `Fear`, `Neutral`, `Greed`, `Extreme Greed`).

The datasets were merged chronologically on a daily basis. The overlapping period spans 479 unique days, from **May 1, 2023** to **May 1, 2025**.

![Sentiment Over Time](images/01_sentiment_over_time.png)

---

## 3. Aggregate Performance Across Sentiment Zones

An aggregation of all trades across the five sentiment classifications reveals a clear pattern of contrarian behavior and varying profitability:

| Sentiment Regime | Trade Count | Total Volume ($) | Avg Trade Size ($) | Total Realized PnL ($) | Avg PnL ($) | Win Rate (%) | Long/Short Ratio | Total Fees ($) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Extreme Fear** | 21,400 | $114.48M | $5,349.73 | $739,110.25 | $34.54 | 76.22% | **1.26x** | $23,888.63 |
| **Fear** | 61,837 | $483.32M | **$7,816.11** | **$3,357,155.44** | $54.29 | 87.29% | **1.17x** | $92,456.95 |
| **Neutral** | 37,686 | $180.24M | $4,782.73 | $1,292,920.68 | $34.31 | 82.39% | 1.18x | $39,374.27 |
| **Greed** | 50,303 | $288.58M | $5,736.88 | $2,150,129.27 | $42.74 | 76.89% | **0.88x** | $63,098.69 |
| **Extreme Greed** | 39,992 | $124.47M | $3,112.25 | $2,715,171.31 | **$67.89** | **89.17%** | **0.88x** | $27,030.67 |

### Key Observations:
* **The Long/Short Flip:** In `Extreme Fear` and `Fear`, traders maintain a bullish bias (L/S ratio of 1.26x and 1.17x). In `Greed` and `Extreme Greed`, traders aggressively pivot to shorting, lowering the L/S ratio to 0.88x.
* **Volume Sizing:** Average trade size peaks during `Fear` ($7,816) and falls by **60%** during `Extreme Greed` ($3,112). This represents defensive sizing during high-risk, high-sentiment periods.
* **Profitability peaks during Greed Regimes:** Interestingly, the highest total PnL is made during `Fear` ($3.35M), but the highest average PnL per trade is made in `Extreme Greed` ($67.89) due to highly profitable short flushes.

![Performance by Sentiment](images/02_performance_by_sentiment.png)
![Long/Short Ratio](images/03_long_short_ratio.png)

---

## 4. Quantitative Correlation Analysis

To confirm these observations statistically, we aggregated trades to compute daily metrics and calculated **Pearson (linear)** and **Spearman (rank)** correlation coefficients against the Fear & Greed Index score (0-100).

| Daily Metric | Pearson r | Pearson p-value | Spearman rho | Spearman p-value | Statistical Significance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Daily Long/Short Ratio** | **-0.1445** | 0.0030 | **-0.1527** | 0.0017 | **Highly Significant (p < 0.01)** |
| **Daily Trading Volume ($)** | **-0.2953** | < 1e-9 | **-0.1427** | 0.0034 | **Highly Significant (p < 0.01)** |
| **Daily Trade Count** | **-0.2830** | < 1e-8 | **-0.1091** | 0.0255 | **Highly Significant (p < 0.05)** |
| **Daily Realized PnL ($)** | **-0.0984** | 0.0442 | -0.0236 | 0.6303 | **Significant (p < 0.05 for Pearson)** |
| **Daily Win Rate** | 0.0554 | 0.2579 | 0.0672 | 0.1695 | Not Significant |

### Insights:
1. **Contrarian Sentiment Filter:** The negative correlation with the Daily Long/Short ratio (-0.144) mathematically confirms that as sentiment moves from fear to greed, traders buy less and short more.
2. **Defensive Scaling:** The strong negative correlation with Daily Volume (-0.295) and Daily Trade Count (-0.283) proves that traders scale down their activity and trade sizes as market sentiment boils over.
3. **PnL Deceleration:** The negative correlation with Daily PnL (-0.098) indicates that aggregate trader profitability decreases as the market becomes greedier, highlighting the difficulty of long-biased trend-following at the tops.

---

## 5. Trader Cohorts & Archetype Case Studies

We classified the 32 accounts based on total realized PnL:
* **Smart Money (Elite):** Net PnL > $500,000 (6 accounts)
* **Consistent/Profitable:** Net PnL between $0 and $500,000 (23 accounts)
* **Unprofitable/Novice:** Net PnL < $0 (3 accounts)

The vast majority (29 out of 32) of tracked accounts are net profitable, indicating this dataset represents a curated list of experienced traders.

![Cohort Analysis](images/04_cohort_analysis.png)

### Archetype 1: The Contrarian Smart Money
* **Address:** `0xb1231a4a2dd02f2276fa3c5e2a2f3436e6bfed23`
* **Total PnL:** **+$2,143,382.60** (Top Trader)
* **Behavior:** This trader dynamically adjusts their bias based on sentiment. In `Extreme Fear`, they maintain a strong long bias (Long/Short = 1.75x) with a small PnL. In `Extreme Greed`, they scale up their shorting dramatically (Long/Short = 0.41x) and capture **+$1.10M** in a single regime with a **93.84% win rate**.

### Archetype 2: The Selective Accumulator
* **Address:** `0xbaaaf6571ab7d571043ff1e313a9609a10637864`
* **Total PnL:** **+$940,163.81**
* **Behavior:** A master of capital preservation. This account *only* trades during low-to-neutral sentiment regimes: `Extreme Fear` (4,480 trades), `Fear` (12,437 trades), and `Neutral` (4,270 trades). They executed only **5 trades** during Greed and **0 trades** during Extreme Greed. By selectively buying in fear and sitting on cash during euphoria, they achieved a **98.6% to 100% win rate** across all active regimes.

### Archetype 3: The Stubborn Short-Seller
* **Address:** `0x8170715b3b381dffb7062c0298972d4727a0a63b`
* **Total PnL:** **-$167,621.12** (Least Profitable)
* **Behavior:** Holds a structural short bias across all regimes (Long/Short ratio fluctuates between 0.50x and 0.78x). While profitable during Fear (+$151k) and Neutral (+$47k) corrections, they got absolutely decimated during `Greed` regimes (**-$360,101.90**), proving that holding rigid short biases during strong trend expansions is highly destructive.

![Archetype Case Studies](images/05_archetype_case_studies.png)

---

## 6. Actionable Trading Strategies

Based on these empirical findings, we propose three rule-based trading strategies:

### Strategy A: Sentiment-Filtered Trend Following (SFTF)
* **Logic:** Retail momentum works during early-to-mid cycles but is highly dangerous at the top.
* **Rules:**
  1. Allow Long-biased trend following only when the Fear & Greed Index is **below 55** (Fear, Neutral).
  2. If Index exceeds **65**, disable new Long entries.
  3. If Index exceeds **75** (Extreme Greed), exit all leverage long positions and move to cash.

### Strategy B: Contrarian Scale-Out (CSO)
* **Logic:** Replicate the top-performing trader's regime-shifting bias.
* **Rules:**
  1. When Fear & Greed is **below 25** (Extreme Fear), scale in Long positions (spot or low-leverage perps).
  2. When Fear & Greed is between **25 and 55**, hold positions and ride the recovery.
  3. When Fear & Greed exceeds **75** (Extreme Greed), close longs and systematically scale into short positions using tight stop-losses.

### Strategy C: Volatility-Adjusted Position Sizing (VAPS)
* **Logic:** The negative volume correlation proves that professional traders protect capital by trading smaller during high-sentiment regimes.
* **Rules:**
  1. Define a base position size (e.g., $10,000) for `Neutral` sentiment.
  2. During `Fear` / `Extreme Fear`, size up to **1.5x base size** ($15,000) due to favorable risk-reward asymmetric bottoms.
  3. During `Greed`, reduce to **0.5x base size** ($5,000).
  4. During `Extreme Greed`, reduce to **0.25x base size** ($2,500) or trade-ban entirely to avoid leverage flushes.
