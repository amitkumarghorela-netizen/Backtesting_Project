from config import ACTIVE_STRATEGY

from strategies.normal_sip import NormalSIPStrategy
from strategies.dynamic_drawdown import DynamicDrawdownStrategy


class StrategyManager:

    @staticmethod
    def get_strategy(portfolio):

        if ACTIVE_STRATEGY.lower() == "normal_sip":
            return NormalSIPStrategy(portfolio)

        elif ACTIVE_STRATEGY.lower() == "dynamic_drawdown":
            return DynamicDrawdownStrategy(portfolio)

        else:
            raise ValueError(
                f"Unknown Strategy : {ACTIVE_STRATEGY}"
            )