"""
=========================================================
Strategy Manager
---------------------------------------------------------
Loads the selected strategy from config.py

Author  : Amit Kumar
Project : Professional Backtesting Framework
=========================================================
"""

from config import ACTIVE_STRATEGY

from strategies.normal_sip import NormalSIPStrategy
from strategies.dynamic_drawdown import DynamicDrawdownStrategy


class StrategyManager:
    """
    Strategy Loader
    """

    STRATEGIES = {

        "normal_sip": NormalSIPStrategy,

        "dynamic_drawdown": DynamicDrawdownStrategy,

    }

    @classmethod
    def get_strategy(cls, portfolio):

        strategy_name = ACTIVE_STRATEGY.lower().strip()

        if strategy_name not in cls.STRATEGIES:

            available = ", ".join(cls.STRATEGIES.keys())

            raise ValueError(

                f"""
Unknown Strategy : {ACTIVE_STRATEGY}

Available Strategies :

{available}
"""

            )

        return cls.STRATEGIES[strategy_name](portfolio)

    @classmethod
    def available_strategies(cls):

        return list(cls.STRATEGIES.keys())