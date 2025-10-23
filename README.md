# 🚀 Binance Futures Trading Bot (Testnet)

A simplified **Python Binance Futures trading bot** built for learning and internship demonstration purposes.

---

## ⚙️ Features

- Place **MARKET**, **LIMIT**, and **STOP_MARKET** orders.
- Works on **Binance Futures Testnet (USDT-M)**.
- Built using official **Binance REST API**.
- Logging of all requests, responses, and errors.
- Modular and reusable code structure.
- CLI-based command-line interface.
- Environment variable-based credential handling.

---

## 🏗️ Tech Stack

- **Language:** Python  
- **Libraries:** `requests`, `python-dotenv`  
- **Exchange:** Binance Futures Testnet

---

## 📂 Project Structure

crypto-trading-bot/
│
├── bot/
│ ├── basic_bot.py
│ ├── utils.py
│ ├── config.py
│
├── logs/
│ └── basic_bot.log
│
├── .env.example
├── requirements.txt
├── README.md
└── main.py


---

## 🔑 Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/crypto-trading-bot.git
   cd crypto-trading-bot
Create a Binance Futures Testnet account

2.**Visit https://testnet.binancefuture.com**

Generate API Key and Secret from your Testnet dashboard.

3.Set up environment

cp .env.example .env
# Fill in your API credentials inside .env


4.Install dependencies

pip install -r requirements.txt