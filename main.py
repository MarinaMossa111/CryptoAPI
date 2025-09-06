"""
 MAIN APPLICATION - Codveda Internship
WHY: Clean entry point that orchestrates the entire application
     Demonstrates modular architecture and separation of concerns
"""

from utils.api_client import get_crypto_price
from utils.data_handler import format_price_data


def main():
    """
    WHY: Main function encapsulates all application logic
         Makes code testable and reusable
    """
    # WHY: Clear user interface with visual appeal and branding
    print("🪙 Crypto Price Tracker")
    print("=" * 40)
    print("Fetching real-time cryptocurrency prices...")
    print()

    # WHY: Curated list of popular cryptocurrencies

    cryptocurrencies = [
        "bitcoin",
        "ethereum",
        "cardano",
        "solana",
        "bnb",
        "xrp",
        "polkadot",
        "dogecoin",
        "litecoin",
        "avalanche",
        "chainlink",
    ]

    # WHY: Sequential processing ensures reliable execution
    #      Easier to debug than parallel processing
    for coin in cryptocurrencies:

        data = get_crypto_price(coin)

        # WHY: Separate formatting function for flexibility
        #      Easy to change presentation without affecting data fetching
        result = format_price_data(data, coin)

        # WHY: Consistent output formatting across all coins
        #      Creates professional, readable output
        print(f"• {result}")

    print()
    print("✅ Price check completed!")


#      Allows both direct execution and import as module
if __name__ == "__main__":
    main()
