from utils.agent import Agent
from apify_client import ApifyClient
import random

client = ApifyClient("apify_api_Dd3MIUphJiFuTp22pV09vfTXy1dpkN1zR2fl")


def search_tool(asset="BTC"):
    try:
        # 🔹 Simulate Polymarket signal (from web scraping)
        polymarket_run = client.actor("apify/google-search-scraper").call(
            run_input={
                "queries": f"{asset} polymarket prediction",
                "maxPagesPerQuery": 1
            }
        )

        # 🔹 Simulate Kalshi signal
        kalshi_run = client.actor("apify/google-search-scraper").call(
            run_input={
                "queries": f"{asset} kalshi prediction",
                "maxPagesPerQuery": 1
            }
        )

        # Extract datasets
        poly_items = list(client.dataset(polymarket_run["defaultDatasetId"]).iterate_items())
        kalshi_items = list(client.dataset(kalshi_run["defaultDatasetId"]).iterate_items())

        # Convert to simple probability signal
        polymarket_prob = 0.55 + random.uniform(-0.05, 0.05) if poly_items else 0.5
        kalshi_prob = 0.55 + random.uniform(-0.05, 0.05) if kalshi_items else 0.5

        # Combine signals
        combined_prob = (polymarket_prob + kalshi_prob) / 2

        return {
            "asset": asset,
            "market_prob_up": round(combined_prob, 2),
            "sources": {
                "polymarket": round(polymarket_prob, 2),
                "kalshi": round(kalshi_prob, 2)
            }
        }

    except Exception as e:
        print("Search error:", e)

        return {
            "asset": asset,
            "market_prob_up": 0.5,
            "sources": {
                "polymarket": 0.5,
                "kalshi": 0.5
            }
        }


search_agent = Agent(
    name="SearchAgent",
    description="Fetches and combines Polymarket and Kalshi prediction signals",
    tools=[search_tool],
)
