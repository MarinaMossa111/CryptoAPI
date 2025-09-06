"""
 API CLIENT MODULE - Codveda Internship
WHY: Dedicated module for API communication following
     separation of concerns principle
"""

import requests
from config import BASE_URL


def get_crypto_price(coin_id="bitcoin"):

    try:
        # WHY: Construct URL dynamically for flexibility and reusability
        #      Allows easy modification for different API endpoints
        url = f"{BASE_URL}/simple/price"

        # WHY: Parameters object makes code readable and easily modifiable
        #      Clear structure shows exactly what data we're requesting
        params = {"ids": coin_id, "vs_currencies": "usd", "include_24hr_change": "true"}
        #      Essential for production-ready applications
        response = requests.get(url, params=params)
        #      Better than manually checking status codes

        response.raise_for_status()

        return response.json()
    except requests.RequestException as e:
        # WHY: Graceful error handling instead of crashing
        #      Provides better user experience with helpful error messages
        return {"error": str(e)}
