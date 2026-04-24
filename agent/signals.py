import logging
logger = logging.getLogger(__name__)

class TradingSignals:
    def __init__(self, client):
        self.client = client

    def get_signal(self, symbol: str) -> dict:
        """
        Simple signal generator based on price momentum
        Returns: BUY / SELL / HOLD
        """
        try:
            price = self.client.get_market_price(symbol)
            
            # Simple logic — expandable with RSI, MACD etc
            signal = {
                "symbol": symbol,
                "price": price,
                "signal": "HOLD",
                "confidence": 0,
                "reason": ""
            }

            # Placeholder logic (replace with real indicators)
            if price > 0:
                signal["signal"] = "BUY"
                signal["confidence"] = 75
                signal["reason"] = "Price momentum positive"

            logger.info(f"Signal generated: {signal}")
            return signal

        except Exception as e:
            logger.error(f"Signal generation failed: {e}")
            raise