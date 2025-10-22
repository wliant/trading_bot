"""
Sample trading strategy (placeholder).

This is a placeholder module to demonstrate the structure
for implementing trading strategies.
"""

class SampleStrategy:
    """
    Sample trading strategy placeholder.

    Real trading strategies would implement signal generation,
    position sizing, risk management, etc.
    """

    def __init__(self, config: dict):
        """
        Initialize strategy with configuration.

        Args:
            config: Strategy configuration parameters
        """
        self.config = config
        self.name = "SampleStrategy"

    def generate_signal(self, market_data: dict) -> str:
        """
        Generate trading signal based on market data.

        Args:
            market_data: Market data dict with OHLCV and indicators

        Returns:
            Signal: "buy", "sell", or "hold"
        """
        # Placeholder logic
        return "hold"

    def calculate_position_size(self, signal: str, account_balance: float) -> float:
        """
        Calculate position size based on signal and account balance.

        Args:
            signal: Trading signal ("buy" or "sell")
            account_balance: Current account balance

        Returns:
            Position size in base currency
        """
        # Placeholder: use 10% of account balance
        if signal in ["buy", "sell"]:
            return account_balance * 0.1
        return 0.0
