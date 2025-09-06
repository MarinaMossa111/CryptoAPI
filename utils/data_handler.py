def format_price_data(data, coin_name):
    """
    WHY: Dedicated formatting function keeps presentation logic separate
         from data fetching logic (Single Responsibility Principle)
    """
    # WHY: Input validation prevents crashes with malformed API responses
    #      Essential for handling real-world API inconsistencies
    if not data or coin_name not in data:
        return " Data currently unavailable"

    try:
        # WHY: .get() with default values prevents KeyError exceptions
        #      Makes code more robust against API response changes
        price = data[coin_name].get("usd", "N/A")
        price_change = data[coin_name].get("usd_24h_change", "N/A")

        # WHY: Format numbers for human readability with proper formatting
        #      Professional presentation enhances user experience
        formatted_price = f"${float(price):,.2f}" if price != "N/A" else "N/A"

        # WHY: Visual indicators (emojis) help users quickly understand data
        #      Improves usability without requiring technical knowledge
        change_emoji = "📈" if price_change != "N/A" and price_change > 0 else "📉"

        # WHY: Formatted string with alignment creates professional table-like output
        #      Consistent formatting across different coin data
        return f"{coin_name.upper():<12} {formatted_price:>12} {change_emoji} {price_change:+.2f}%"

    except (ValueError, TypeError) as e:
        # WHY: Specific exception handling for data conversion errors
        #      Prevents crashes from unexpected data types
        return f" Error processing data: {str(e)}"
