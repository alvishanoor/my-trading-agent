import logging
from agent.binance_client import BinanceTestnetClient
from agent.signals import TradingSignals
from agent.logging_config import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

class TradingAgent:
    def __init__(self):
        logger.info("Initializing Trading Agent...")
        self.client = BinanceTestnetClient()
        self.signals = TradingSignals(self.client)
        logger.info("Trading Agent ready!")

    def get_balance(self):
        logger.info("Fetching account balance...")
        balance = self.client.get_account_balance()
        return balance

    def analyze(self, symbol: str):
        logger.info(f"Analyzing {symbol}...")
        signal = self.signals.get_signal(symbol)
        return signal

    def execute_market_order(self, symbol: str, side: str, quantity: float):
        logger.info(f"Executing MARKET {side} order → {symbol} qty:{quantity}")
        order = self.client.place_market_order(symbol, side, quantity)
        return order

    def execute_limit_order(self, symbol: str, side: str, quantity: float, price: float):
        logger.info(f"Executing LIMIT {side} order → {symbol} qty:{quantity} price:{price}")
        order = self.client.place_limit_order(symbol, side, quantity, price)
        return order

    def get_open_orders(self, symbol: str):
        logger.info(f"Fetching open orders for {symbol}...")
        orders = self.client.get_open_orders(symbol)
        return orders