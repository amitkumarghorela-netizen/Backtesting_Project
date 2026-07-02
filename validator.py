import pandas as pd


class StrategyValidator:

    def __init__(self, report_file):

        self.df = pd.read_csv(report_file)

    def validate(self):

        print("\n")
        print("=" * 90)
        print("FIRST 15 SIP TRANSACTIONS")
        print("=" * 90)

        print(
            self.df[
                [
                    "Date",
                    "Price",
                    "HWM",
                    "Drawdown",
                    "Slabs",
                    "Investment",
                    "Units",
                    "Total Units",
                ]
            ].head(15)
        )

        print("\n")
        print("=" * 90)
        print("LAST 15 SIP TRANSACTIONS")
        print("=" * 90)

        print(
            self.df[
                [
                    "Date",
                    "Price",
                    "HWM",
                    "Drawdown",
                    "Slabs",
                    "Investment",
                    "Units",
                    "Total Units",
                ]
            ].tail(15)
        )

        print("\n")

        print("Maximum SIP :", self.df["Investment"].max())

        print("Minimum SIP :", self.df["Investment"].min())

        print("Highest Drawdown :", self.df["Drawdown"].max())

        print("Total SIPs :", len(self.df))