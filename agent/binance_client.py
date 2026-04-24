import os
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

class BinanceTestnetClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")
        self.base_url = os.getenv("BINANCE_BASE_URL")
        
        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )
        logger.info("Binance Testnet client initialized")

    def get_account_balance(self):
        try:
            balance = self.client.futures_account_balance()
            logger.info(f"Balance fetched: {balance}")
            return balance
        except BinanceAPIException as e:
            logger.error(f"Balance fetch failed: {e}")
            raise

    def get_market_price(self, symbol: str):
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            price = float(ticker['price'])
            logger.info(f"{symbol} price: {price}")
            return price
        except BinanceAPIException as e:
            logger.error(f"Price fetch failed: {e}")
            raise

    def place_market_order(self, symbol: str, side: str, quantity: float):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Market order placed: {order}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Market order failed: {e}")
            raise

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logger.info(f"Limit order placed: {order}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Limit order failed: {e}")
            raise

    def get_open_orders(self, symbol: str):
        try:
            orders = self.client.futures_get_open_orders(symbol=symbol)
            logger.info(f"Open orders: {orders}")
            return orders
        except BinanceAPIException as e:
            logger.error(f"Open orders fetch failed: {e}")
            raise