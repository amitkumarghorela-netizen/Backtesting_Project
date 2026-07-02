import os
import pandas as pd

from config import *
from portfolio import Portfolio
from strategy_manager import StrategyManager


class Backtester:

    def __init__(self, ticker):

        self.ticker = ticker

        self.file = os.path.join(
            DATA_FOLDER,
            f"{ticker}.csv"
        )

        self.df = pd.read_csv(self.file)

        self.df["Date"] = pd.to_datetime(
            self.df["Date"]
        )

        self.df = self.df.sort_values(
            "Date"
        ).reset_index(drop=True)

        self.portfolio = Portfolio()

        self.strategy = StrategyManager.get_strategy(
            self.portfolio
        )

        self.report = []

    # =====================================

    def run(self):

        months = pd.date_range(

            start=self.df["Date"].min(),

            end=self.df["Date"].max(),

            freq="MS"

        )

        for month in months:

            rows = self.df[
                self.df["Date"] >= month
            ]

            if rows.empty:
                continue

            row = rows.iloc[0]

            result = self.strategy.execute(row)

            result["Total Units"] = round(

                self.portfolio.total_units,

                6

            )

            self.report.append(result)

        # ==============================

        last_price = float(

            self.df.iloc[-1][PRICE_COLUMN]

        )

        last_date = self.df.iloc[-1]["Date"]

        value = self.portfolio.portfolio_value(

            last_price

        )

        profit = self.portfolio.profit(

            last_price

        )

        xirr = self.portfolio.calculate_xirr(

            last_date,

            last_price

        )

        print()

        print("=" * 60)

        print(self.ticker)

        print("=" * 60)

        print(f"Strategy   : {ACTIVE_STRATEGY}")

        print(f"Investment : ₹{self.portfolio.total_investment:,.0f}")

        print(f"Units      : {self.portfolio.total_units:,.4f}")

        print(f"Value      : ₹{value:,.2f}")

        print(f"Profit     : ₹{profit:,.2f}")

        print(f"XIRR       : {xirr*100:.2f}%")

        report_df = pd.DataFrame(self.report)

        os.makedirs(
            REPORT_FOLDER,
            exist_ok=True
        )

        report_df.to_csv(

            os.path.join(

                REPORT_FOLDER,

                f"{self.ticker}_Report.csv"

            ),

            index=False

        )

        return {

            "Ticker": self.ticker,

            "Strategy": ACTIVE_STRATEGY,

            "Investment": self.portfolio.total_investment,

            "Units": self.portfolio.total_units,

            "Value": value,

            "Profit": profit,

            "XIRR": xirr

        }