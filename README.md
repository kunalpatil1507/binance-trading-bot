# 🚀 Binance Futures Trading Bot (Testnet)

A **simplified Python trading bot** for Binance Futures Testnet that allows users to safely place **market** and **limit** orders using **fake funds**.  
Perfect for learning, testing strategies, or demonstrating Python trading automation skills.

---

## 🧩 Features
- Connects to **Binance Futures Testnet**  
- Supports **Market Orders** (instant execution)  
- Supports **Limit Orders** (execute at specified price)  
- Supports both **BUY** and **SELL** sides  
- Command-line interface for interactive trading  
- Logs all actions, requests, responses, and errors  
- Easy to extend with advanced order types (Stop-Limit, OCO, etc.)

---

## 📁 Project Folder Structure
binance-trading-bot/
│
├── main.py # Entry point for the bot
├── bot/
│ ├── init.py
│ ├── basic_bot.py # Core trading logic
│ ├── config.py # API keys and configuration
│ ├── cli.py # Command-line interface
│ └── logger.py # Logging setup
├── logs/
│ └── basic_bot.log # Auto-generated runtime logs
├── requirements.txt # Python dependencies
├── README.md # This file
└── .gitignore # Files to ignore in Git

yaml
Copy code

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

git clone https://github.com/<your-username>/binance-trading-bot.git
cd binance-trading-bot

2️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt

3️⃣ Configure API keys
Edit bot/config.py and add your Binance Testnet API key and secret:

python
Copy code
API_KEY = "YOUR_TESTNET_API_KEY"
API_SECRET = "YOUR_TESTNET_API_SECRET"
Create keys at Binance Futures Testnet

▶️ Running the Bot
bash
Copy code
python main.py
You will see an interactive prompt. Type help to view available commands.

💬 Example Commands
bash
Copy code
balance
buy_market BTCUSDT 0.001
sell_market BTCUSDT 0.001
buy_limit BTCUSDT 0.001 60000
sell_limit BTCUSDT 0.001 65000
cancel BTCUSDT
exit
balance → Shows your account balance

buy_market / sell_market → Executes market orders immediately

buy_limit / sell_limit → Executes limit orders at the specified price

cancel SYMBOL → Cancels all open orders for a symbol

exit → Stops the bot

🪵 Logging
All activity is automatically logged in:

bash
Copy code
logs/basic_bot.log
Example log entries:

python
Copy code
2025-10-23 16:05:21 - INFO - Market order placed: {'symbol': 'BTCUSDT', ...}
2025-10-23 16:06:10 - INFO - Cancelled all open orders for BTCUSDT
🛠️ Optional Enhancements
Add advanced order types: Stop-Limit, OCO, Grid, TWAP

Connect a Flask UI or web dashboard

Add WebSocket streaming for real-time market updates

Implement trading strategies for testing

👨‍💻 Author
Kunal Patil
Intern | Python Developer | AI/ML Enthusiast
📍 Mumbai, India
📧 kunal.patil15072004@gmail.com
🔗 LinkedIn

⚖️ License
This project is MIT licensed — feel free to modify and use for educational purposes.

yaml
Copy code
