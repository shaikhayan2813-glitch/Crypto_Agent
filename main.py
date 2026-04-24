import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from agents.llm_agent import explain_trade
from agents.search_agent import search_agent
from agents.data_agent import data_agent
from agents.prediction_agent import prediction_agent
from agents.risk_agent import risk_agent
from agents.feedback_agent import feedback_agent
from utils.logger import log_result
import random


def get_actual():
    return random.choice(["UP", "DOWN"])


def run():
    print("\n--- MULTI-ASSET RUN ---")

    assets = ["BTCUSDT", "ETHUSDT"]

    for asset in assets:
        print(f"\n--- {asset} ---")

        market = search_agent.run()
        prices = data_agent.run(asset)

        pred = prediction_agent.run(prices)
        decision = risk_agent.run(pred, market["market_prob_up"])

        # 🔥 Arbitrage logic
        model_conf = pred["confidence"]
        market_conf = market["market_prob_up"]

        if pred["prediction"] == "UP" and model_conf > market_conf:
            print("🔥 Arbitrage: Market underestimates UP")

        elif pred["prediction"] == "DOWN" and (1 - model_conf) > (1 - market_conf):
            print("🔥 Arbitrage: Market overestimates UP")

        actual = get_actual()
        feedback = feedback_agent.run(pred["prediction"], actual)

        # 📊 Clean Output
        print(f"\n📊 Asset: {asset}")
        print(f"Model Prediction: {pred['prediction']} ({pred['confidence']})")
        print(f"Market Probability: {market['market_prob_up']}")
        print(f"Decision: {decision['action']} | Bet Size: {decision['bet_size']}")
        print(f"Actual: {actual}")
        print(f"Accuracy: {feedback['accuracy']}")

        # 🔍 Insight
        if pred["prediction"] == "UP" and pred["confidence"] > market["market_prob_up"]:
            print("🔥 Insight: Model is more bullish than market → potential arbitrage")

        elif pred["prediction"] == "DOWN":
            print("⚠️ Insight: Market may be overestimating upward movement")

        # 🤖 AI Explanation (LLM)
        try:
            explanation = explain_trade(pred, market["market_prob_up"])
            print("🤖 AI Insight:", explanation)
        except Exception as e:
            print("LLM Error:", e)

        # 📝 Logging
        log_result(asset, pred, decision, actual, feedback)


if __name__ == "__main__":
    run()