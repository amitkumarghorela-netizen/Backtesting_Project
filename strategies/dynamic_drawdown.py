import math

from config import BASE_SIP, STEP_INCREASE, DRAWDOWN_STEP
from strategies.base_strategy import BaseStrategy


class DynamicDrawdownStrategy(BaseStrategy):

    def __init__(self, portfolio):
        super().__init__(portfolio)
        self.hwm = None

    def execute(self, row):

        price = float(row["Adj Close"])
        date = row["Date"]

        # First Buy
        if self.hwm is None:
            self.hwm = price

        # Update High Water Mark
        if price > self.hwm:
            self.hwm = price

        drawdown = (self.hwm - price) / self.hwm

        slabs = math.floor(drawdown / (DRAWDOWN_STEP / 100))

        investment = BASE_SIP

        if price < self.hwm:
            investment += slabs * STEP_INCREASE

        units = self.portfolio.buy(
            date=date,
            price=price,
            amount=investment
        )

        return {
            "Date": date,
            "Price": round(price, 2),
            "HWM": round(self.hwm, 2),
            "Drawdown": round(drawdown * 100, 2),
            "Slabs": slabs,
            "Investment": investment,
            "Units": units
        }