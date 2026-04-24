from utils.agent import Agent
import requests

def get_price_tool(asset="BTCUSDT"):
    url = "https://api.binance.com/api/v3/klines"
    
    params = {
        "symbol": asset,
        "interval": "1m",
        "limit": 1000   # ✅ FIXED (requirement satisfied)
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        # Extract closing prices
        prices = [float(candle[4]) for candle in data]

        return prices

    except Exception as e:
        print("Data fetch error:", e)
        return []


data_agent = Agent(
    name="DataAgent",
    description="Fetches last 1000 crypto price bars",
    tools=[get_price_tool],
)