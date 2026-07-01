# Project Datasets

This directory contains the primary datasets used in the analysis of trader performance and market sentiment.

## 1. Hyperliquid Trader Data (`hyperliquid_trader_data.csv`)

This file contains historical trade execution logs for 32 unique trader accounts on the Hyperliquid perp exchange.

### Schema:
* **Account**: The unique wallet address of the trader.
* **Coin**: The underlying token/asset being traded (e.g. BTC, ETH, SOL, HYPE, etc.).
* **Execution Price**: The price at which the trade executed.
* **Size Tokens**: The size of the trade measured in native tokens.
* **Size USD**: The size of the trade in USD.
* **Side**: The transaction type (`BUY` or `SELL`).
* **Timestamp IST**: The date and time of execution in India Standard Time (`DD-MM-YYYY HH:MM`).
* **Start Position**: The starting position size of the trader before this execution.
* **Direction**: The trade category (`Open Long`, `Close Long`, `Open Short`, `Close Short`, `Buy`, `Sell`, etc.).
* **Closed PnL**: Realized profit and loss for the transaction in USD.
* **Transaction Hash**: The on-chain transaction hash.
* **Order ID**: Unique order identifier.
* **Crossed**: Boolean indicating if the order crossed the order book spread.
* **Fee**: Transaction fee paid in USD.
* **Trade ID**: Unique identifier for the trade execution.
* **Timestamp**: Epoch timestamp.

## 2. Bitcoin Market Sentiment Dataset (`bitcoin_sentiment_data.csv`)

This file contains daily records of the Bitcoin Fear & Greed Index, representing crowd market sentiment.

### Schema:
* **timestamp**: Epoch timestamp.
* **value**: Sentiment score ranging from 0 to 100:
  * **0 - 25**: Extreme Fear
  * **26 - 45**: Fear
  * **46 - 55**: Neutral
  * **56 - 75**: Greed
  * **76 - 100**: Extreme Greed
* **classification**: Textual representation of the sentiment score (`Extreme Fear`, `Fear`, `Neutral`, `Greed`, `Extreme Greed`).
* **date**: Date in `YYYY-MM-DD` format.

## Overlap Period
The analysis is focused on the period from **2023-05-01 to 2025-05-01** (479 days of overlapping trading and sentiment records).
