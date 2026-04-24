import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def explain_trade(pred, market):
    prompt = f"""
    Prediction: {pred}
    Market Probability: {market}

    Give a SHORT answer:
    - why this prediction makes sense
    - whether arbitrage exists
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

    if "choices" not in result:
        return f"LLM Error: {result}"

    return result["choices"][0]["message"]["content"]