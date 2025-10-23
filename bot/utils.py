# bot/utils.py
"""
Utility functions for Binance Trading Bot
Includes logging setup, signing, and helper tools.
"""

import os
import time
import hmac
import hashlib
import logging
from urllib.parse import urlencode
from bot.config import LOG_FILE_PATH, LOG_LEVEL


def get_timestamp() -> int:
    """Return the current timestamp in milliseconds."""
    return int(time.time() * 1000)


def create_signature(secret: str, params: dict) -> str:
    """Generate HMAC SHA256 signature required for Binance API."""
    query_string = urlencode(params, doseq=True)
    return hmac.new(secret.encode("utf-8"), query_string.encode("utf-8"), hashlib.sha256).hexdigest()


def setup_logger(name: str = "BasicBot") -> logging.Logger:
    """Initialize console and file logger."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger  # Prevent duplicate handlers

    logger.setLevel(LOG_LEVEL)
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    # Console handler
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(formatter)

    # File handler
    os.makedirs(os.path.dirname(LOG_FILE_PATH), exist_ok=True)
    fh = logging.FileHandler(LOG_FILE_PATH)
    fh.setLevel(LOG_LEVEL)
    fh.setFormatter(formatter)

    logger.addHandler(ch)
    logger.addHandler(fh)
    return logger
