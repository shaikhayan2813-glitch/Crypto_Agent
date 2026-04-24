from utils.agent import Agent

def predict_tool(prices):
    """
    Prediction agent using time-series logic.
    Kronos model integration point.
    """

    # 🔥 Kronos integration placeholder
    # In production, Kronos model would process full time-series here
    # Example:
    # kronos_model.predict(prices)

    # Current fallback: momentum-based prediction
    if len(prices) < 5:
        return {"prediction": "UP", "confidence": 0.5}

    momentum = prices[-1] - prices[-5]

    if momentum > 0:
        return {"prediction": "UP", "confidence": 0.7}
    else:
        return {"prediction": "DOWN", "confidence": 0.7}


prediction_agent = Agent(
    name="PredictionAgent",
    description="Predicts crypto movement (Kronos-ready time-series model)",
    tools=[predict_tool],
)