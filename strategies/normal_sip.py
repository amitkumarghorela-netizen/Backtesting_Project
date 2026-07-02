from strategies.base_strategy import BaseStrategy
from config import BASE_SIP


class NormalSIPStrategy(BaseStrategy):

    def execute(self, row):

        price = float(row["Adj Close"])
        date = row["Date"]

        units = self.portfolio.buy(
            date=date,
            price=price,
            amount=BASE_SIP
        )

        return {

            "Date": date,

            "Price": round(price, 2),

            "HWM": "",

            "Drawdown": "",

            "Slabs": "",

            "Investment": BASE_SIP,

            "Units": units

        }