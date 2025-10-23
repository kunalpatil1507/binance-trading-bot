# main.py
"""
CLI Entry point for the Binance Futures Trading Bot.
"""

import os
import argparse
from dotenv import load_dotenv
from bot.basic_bot import BasicBot

load_dotenv()


def parse_args():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot CLI")
    parser.add_argument("--symbol", required=True, help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP_MARKET"], help="Order type")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price for LIMIT order")
    parser.add_argument("--stopPrice", type=float, help="Stop price for STOP_MARKET order")
    return parser.parse_args()


def main():
    args = parse_args()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("❌ Missing API credentials. Add them to your .env file.")
        return

    bot = BasicBot(api_key, api_secret)

    print(f"📤 Placing {args.type} order: {args.side} {args.symbol} Quantity={args.quantity}")
    result = bot.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price,
        stopPrice=args.stopPrice,
    )

    print("\n✅ Order Result:")
    print(result)


if __name__ == "__main__":
    main()
