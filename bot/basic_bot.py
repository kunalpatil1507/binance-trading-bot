# bot/basic_bot.py
"""
Core Binance Futures Trading Bot class.
Supports MARKET, LIMIT, and STOP_MARKET orders.
"""

import requests
from bot.utils import get_timestamp, create_signature, setup_logger
from bot.config import TESTNET_BASE_URL, ORDER_ENDPOINT


class BasicBot:
    def __init__(self, api_key: str, api_secret: str, base_url: str = TESTNET_BASE_URL):
        """
        Initialize Binance Futures Bot.
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})
        self.logger = setup_logger()

        self.logger.debug(f"Bot initialized with base URL: {self.base_url}")

    def _post(self, endpoint: str, params: dict) -> dict:
        """
        Send a signed POST request to Binance Futures API.
        """
        url = f"{self.base_url}{endpoint}"
        params["timestamp"] = get_timestamp()
        params["signature"] = create_signature(self.api_secret, params)

        try:
            self.logger.info(f"Sending POST request to {endpoint} with params: {params}")
            response = self.session.post(url, params=params, timeout=10)
            self.logger.debug(f"Response status: {response.status_code}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Request error: {e}")
            return {"error": str(e)}

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float = None,
                    price: float = None, stopPrice: float = None, timeInForce: str = "GTC") -> dict:
        """
        Place MARKET, LIMIT, or STOP_MARKET order on Binance Futures Testnet.
        """
        payload = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
        }

        if order_type == "LIMIT":
            payload.update({"price": str(price), "quantity": str(quantity), "timeInForce": timeInForce})
        elif order_type == "MARKET":
            payload["quantity"] = str(quantity)
        elif order_type == "STOP_MARKET":
            payload.update({"stopPrice": str(stopPrice), "quantity": str(quantity)})
        else:
            raise ValueError("Unsupported order type")

        result = self._post(ORDER_ENDPOINT, payload)
        self.logger.info(f"Order Response: {result}")
        return result
