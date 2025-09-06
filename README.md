🪙 Crypto Price Tracker - Codveda Internship Project

A real-time cryptocurrency price tracking application with both command-line interface and web interface built with Python and Flask. This project demonstrates API integration, modular design, and professional development practices.

✨ Features

🔧 Core Functionality

· Real-time price fetching from CoinGecko API
· Support for multiple cryptocurrencies (Bitcoin, Ethereum, Cardano, Solana)
· 24-hour price change tracking
· Dual interface implementation (CLI + Web)

🎨 User Experience

· Beautiful formatted output with visual emojis (📈📉)
· Clean command-line interface with organized output
· Responsive web interface using Flask
· User-friendly error messages and graceful degradation

🔒 Security & Maintenance

· Secure API key management using environment variables
· Modular architecture for easy maintenance and testing
· Comprehensive error handling and data validation
· Rate limiting awareness and timeout management

🛠 Technologies Used

· Python 3.8+ - Core programming language
· Requests - HTTP library for API communication
· Flask - Lightweight web application framework
· python-dotenv - Environment variables management
· CoinGecko API - Free cryptocurrency data source
· JSON - Data serialization and parsing

🚀 Installation & Setup

Prerequisites

· Python 3.8 or higher
· Free CoinGecko API account (sign up here)
· Git (for version control)

Installation Steps

1. Clone the repository
   bash
   git clone <your-repository-url>
   cd API_Integration
   
2. Create virtual environment
   bash
   python -m venv venv
   
3. Activate environment
   bash
   # Windows:
   venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   
4. Install dependencies
   bash
   pip install -r requirements.txt
   
5. Environment setup Create .env file and add your API key:
   
   COINGECKO_API_KEY=your_actual_api_key_here
   

Running the Application

Command Line Version:

bash
python main.py


Web Version:

bash
python app.py


Then visit: http://localhost:5000

📁 Project Structure


API_Integration/
├── app.py                 # Flask web application
├── main.py               # Command-line interface
├── config.py             # Configuration settings
├── requirements.txt      # Dependencies list
├── .env                  # Environment variables (git-ignored)
├── .gitignore           # Git exclusion rules
└── utils/
    ├── __init__.py       # Package initialization
    ├── api_client.py     # API communication handler
    └── data_handler.py   # Data processing and formatting


💻 How to Use

Command Line Interface

bash
# Track multiple cryptocurrencies
python main.py

# Expected output:
🪙 Crypto Price Tracker
========================================
• BITCOIN      $60,000.00 📈 +2.50%
• ETHEREUM     $3,000.00 📉 -1.20%
• CARDANO      $0.50 📈 +5.30%
• SOLANA       $100.00 📉 -0.80%

✅ Price check completed!


Web Interface

1. Start the server: python app.py
2. Open browser: http://localhost:5000
3. View real-time prices in web format

⚡ Challenges & Solutions

🔍 API Rate Limiting

Challenge: Free API tier has strict rate limits (10-50 calls/minute)
Solution: Implemented timeout handling and error recovery mechanisms

🛡 Security Concerns

Challenge: Protecting API keys from exposure in version control
Solution: Environment variables with .gitignore protection

🔄 Data Consistency

Challenge: API response format variations and unexpected data types
Solution: Robust validation with fallback values and exception handling

🌐 Network Reliability

Challenge: Unstable internet connections affecting API calls
Solution: Comprehensive error handling with user-friendly messages

🎓 Learning Outcomes

· API Integration: RESTful API consumption with authentication
· Error Handling: Graceful degradation instead of application crashes
· Modular Design: Separation of concerns and code reusability
· Security Practices: Environment variables and sensitive data protection
· User Experience: Designing intuitive interfaces for different users
· Project Architecture: Organizing codebase for maintainability
· Version Control: Professional Git practices and .gitignore management

🔮 Future Enhancements

· Price alerts and notification system
· Historical data and chart visualization
· Portfolio tracking functionality
· Mobile application version
· Additional exchange integrations
· Automated testing suite
· Deployment to cloud platform

---

Codveda Technology Internship - Task: API Integration - Level 2
Domain: Python Development
Learning Focus: API integration

This project demonstrates practical implementation of API integration concepts while following industry best practices for security, maintenance, and user experience.