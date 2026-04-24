# 🚀 CrowdWisdom Trading – Crypto Prediction Agent

> A multi-agent AI system that predicts short-term crypto price movements using market intelligence, time-series data, risk management, and LLM-based reasoning.

---

## 🧠 Project Motivation

Financial markets are not just about predicting direction—they are about:

- Probabilities  
- Risk management  
- Information asymmetry  

This project simulates a **real-world trading intelligence system** by combining:

- Market sentiment (Polymarket + Kalshi)
- Quantitative signals (price data)
- Probabilistic decision-making (Kelly Criterion)
- Explainable AI (LLM reasoning)

---

## ⚙️ System Architecture

Search Agent → Data Agent → Prediction Agent → Risk Agent → LLM Agent → Feedback Agent

---

## 🔍 Agent Breakdown

### 🔹 Search Agent
- Uses **Apify** to gather market sentiment  
- Simulates **Polymarket & Kalshi probabilities**  
- Outputs probability of price moving UP  

---

### 🔹 Data Agent
- Fetches **1000 1-minute candles** from Binance API  
- Provides high-frequency time-series data  

---

### 🔹 Prediction Agent
- Momentum-based prediction logic  
- Designed as a **Kronos integration point**  
- Outputs:
  - Direction (UP / DOWN)
  - Confidence score  

---

### 🔹 Risk Agent
- Implements **Kelly Criterion**  
- Converts predictions into:
  - Trade direction  
  - Optimal bet size  

---

### 🔹 LLM Agent
- Uses **OpenRouter**  
- Generates:
  - Reasoning behind prediction  
  - Arbitrage insights  

---

### 🔹 Feedback Agent
- Tracks prediction accuracy  
- Enables a **self-improving feedback loop**  

---

## 📊 Key Features

- ✅ Multi-agent architecture  
- ✅ Multi-asset support (BTC, ETH, etc.)  
- ✅ Market + model signal fusion  
- ✅ Arbitrage opportunity detection  
- ✅ Risk-aware decision making  
- ✅ LLM-based explainability  
- ✅ Logging & error handling  
- ✅ Scalable design  
- ✅ Interactive Streamlit UI  

---

## 🖥️ Demo (Streamlit UI)

The UI allows users to:

- Enter crypto symbols (BTCUSDT, ETHUSDT, etc.)  
- Run predictions interactively  
- View:
  - Prediction (UP / DOWN)  
  - Confidence score  
  - Market probability  
  - Risk-adjusted decision  
  - AI-generated explanation  

---

## ⚡ Performance Optimization

- Caching used for API-heavy operations (Apify & Binance)  
- Optional LLM toggle for faster execution  
- Safe execution wrapper to prevent crashes  

---

## 📈 Example Output
Asset: BTCUSDT
Prediction: UP (0.65)
Market Probability: 0.55
Decision: UP | Bet Size: 0.3
