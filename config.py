import os
from dotenv import load_dotenv

# Initialize environment variables from .env file
# This keeps our API key secure and out of the codebase
load_dotenv()


# Retrieve the API key from environment variables
# Using os.getenv() for secure access to sensitive data
API_KEY = os.getenv("COINGECKO_API_KEY")

# Define the base API endpoint for CoinGecko
# We'll build specific requests by appending to this URL
BASE_URL = "https://api.coingecko.com/api/v3"
