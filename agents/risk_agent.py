from utils.agent import Agent

def risk_tool(prediction: dict, market_prob: float = 0.5):
    p = prediction["confidence"]
    b = 1  # simple odds

    kelly = (p * (b + 1) - 1) / b
    kelly = max(0, kelly)

    return {
        "action": prediction["prediction"],
        "bet_size": round(kelly, 2)
    }


risk_agent = Agent(
    name="RiskAgent",
    description="Calculates position size using Kelly Criterion",
    tools=[risk_tool],
)