import streamlit as st
import datetime

from agents.search_agent import search_agent
from agents.data_agent import data_agent
from agents.prediction_agent import prediction_agent
from agents.risk_agent import risk_agent
from agents.feedback_agent import feedback_agent
from agents.llm_agent import explain_trade


# ===============================
# 🎨 UI CONFIG
# ===============================
st.set_page_config(page_title="Crypto Agent", layout="wide")

st.markdown("""
<style>
.main { background-color: #0E1117; }
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 20px;
}
.title { font-size: 40px; font-weight: bold; }
.subtitle { color: #aaa; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">📊 CrowdWisdom Crypto Prediction Agent BY AYAN</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Multi-agent AI system (Polymarket + Kalshi + Kronos-ready + Kelly Risk)</div>', unsafe_allow_html=True)


# ===============================
# 🔍 USER INPUT
# ===============================
assets_input = st.text_input("🔍 Enter crypto symbols (comma separated)", "BTCUSDT,ETHUSDT")

use_llm = st.checkbox("Enable AI Explanation (slower)", value=True)

run_button = st.button("🚀 Run Prediction")


# ===============================
# ⚡ CACHING (Performance)
# ===============================
@st.cache_data(ttl=120)
def get_market(asset):
    return search_agent.run(asset)

@st.cache_data(ttl=120)
def get_prices(asset):
    return data_agent.run(asset)


# ===============================
# 🛡️ SAFE EXECUTION
# ===============================
def safe_run(func, *args):
    try:
        return func(*args)
    except Exception as e:
        return {"error": str(e)}


# ===============================
# 📝 LOGGING
# ===============================
def log_result(asset, pred, decision, actual, feedback):
    with open("results.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} | {asset} | {pred} | {decision} | {actual} | {feedback}\n")


# ===============================
# 🚀 MAIN EXECUTION
# ===============================
if run_button:
    assets = [a.strip().upper() for a in assets_input.split(",")]

    st.caption(f"⚡ Processing {len(assets)} assets (scalable multi-agent system)")

    with st.spinner("Running multi-agent pipeline..."):

        for asset in assets:
            st.markdown(f"## 📌 {asset}")

            # 🔄 Safe + Cached calls
            market = safe_run(get_market, asset)
            prices = safe_run(get_prices, asset)

            if "error" in market or "error" in prices:
                st.error("Error fetching data")
                continue

            pred = safe_run(prediction_agent.run, prices)
            decision = safe_run(risk_agent.run, pred, market["market_prob_up"])

            # Fake actual (for demo)
            import random
            actual = random.choice(["UP", "DOWN"])
            feedback = safe_run(feedback_agent.run, pred["prediction"], actual)

            # ===============================
            # 📊 METRICS
            # ===============================
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("📈 Prediction", pred["prediction"])

            with col2:
                st.metric("🎯 Confidence", pred["confidence"])

            with col3:
                st.metric("🌐 Market Prob", market["market_prob_up"])

            # ===============================
            # 🧠 DECISION
            # ===============================
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### 🧠 Decision")
            st.json(decision)
            st.markdown('</div>', unsafe_allow_html=True)

            # ===============================
            # 📊 SIGNAL
            # ===============================
            if pred["prediction"] == "UP":
                st.success("📈 Bullish Signal Detected")
            else:
                st.error("📉 Bearish Signal Detected")

            # ===============================
            # 🤖 LLM INSIGHT
            # ===============================
            if use_llm:
                try:
                    explanation = explain_trade(pred, market["market_prob_up"])
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.markdown("### 🤖 AI Insight")
                    st.write(explanation)
                    st.markdown('</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.warning(f"LLM Error: {e}")

            # ===============================
            # 📊 FEEDBACK
            # ===============================
            st.write("### 📊 Feedback")
            st.write(feedback)

            # ===============================
            # 📝 LOGGING
            # ===============================
            log_result(asset, pred, decision, actual, feedback)

            # ===============================
            # 📌 SOURCE INFO
            # ===============================
            st.caption("Source: Polymarket + Kalshi via Apify | Data: Binance 1m candles")

            st.divider()