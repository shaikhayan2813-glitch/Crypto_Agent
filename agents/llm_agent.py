import requests

API_KEY = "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"

def explain_trade(pred, market):
    prompt = f"""
    Prediction: {pred}
    Market Probability: {market}

    Explain briefly:
    1. Why this prediction makes sense
    2. If there is an arbitrage opportunity
    """

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "openrouter/free",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    result = response.json()

    # ✅ Handle errors safely
    if "choices" not in result:
        return f"LLM Error: {result}"

    return result["choices"][0]["message"]["content"]