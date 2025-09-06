from flask import Flask, render_template_string
from utils.api_client import get_crypto_price
from utils.data_handler import format_price_data

# WHY: Flask for lightweight web application framework


app = Flask(__name__)


@app.route("/")
def home():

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

    results = []
    for coin in cryptocurrencies:
        data = get_crypto_price(coin)
        result = format_price_data(data, coin)
        results.append(result)

    html = """
    <html>
    <head>
        <title>🪙 Crypto Price Tracker</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f9f9f9; }
            h1 { color: #333; }
            table { border-collapse: collapse; width: 70%; margin-top: 20px; }
            th, td { border: 1px solid #ddd; padding: 12px; text-align: center; }
            th { background-color: #333; color: white; }
            tr:nth-child(even) { background-color: #f2f2f2; }
            .up { color: green; font-weight: bold; }
            .down { color: red; font-weight: bold; }
        </style>
    </head>
    <body>
        <h1>🪙 Crypto Price Tracker</h1>
        <hr>
        <p>Fetching real-time cryptocurrency prices...</p>
        <table>
            <tr>
                <th>Coin</th>
                <th>Price (USD)</th>
                <th>24h Change</th>
            </tr>
            {% for r in results %}
                {% set parts = r.split() %}
                <tr>
                    <td>{{ parts[0] }}</td>
                    <td>{{ parts[1] }}</td>
                    <td class="{{ 'up' if '📈' in r else 'down' }}">{{ parts[2] }} {{ parts[3] }}</td>
                </tr>
            {% endfor %}
        </table>
        <p>✅ Price check completed!</p>
    </body>
    </html>
    """

    # WHY: Web template allows beautiful UI with minimal code
    # Separates HTML presentation from Python logic
    return render_template_string(html, results=results)


if __name__ == "__main__":
    app.run(debug=True)
