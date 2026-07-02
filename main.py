import os
import pandas as pd

from config import STOCKS, REPORT_FOLDER
from backtester import Backtester
from report_generator import format_summary


def main():

    print("\n")
    print("=" * 70)
    print("        STOCK BACKTESTING SOFTWARE")
    print("=" * 70)

    summary = []

    for ticker in STOCKS:

        print(f"\nRunning Backtest : {ticker}")

        try:

            bt = Backtester(ticker)

            result = bt.run()

            summary.append(result)

            print(f"{ticker} Completed Successfully.")

        except Exception as e:

            print(f"{ticker} Failed : {e}")

    if len(summary) == 0:

        print("\nNo Backtest Completed.")

        return

    summary_df = pd.DataFrame(summary)

    os.makedirs(REPORT_FOLDER, exist_ok=True)

    output_file = os.path.join(
        REPORT_FOLDER,
        "Summary.xlsx"
    )

    summary_df.to_excel(
        output_file,
        index=False
    )

    format_summary(output_file)

    print("\n")
    print("=" * 70)
    print("BACKTEST COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print(summary_df)

    print(f"\nSummary Saved : {output_file}")


if __name__ == "__main__":
    main()
    from validator import StrategyValidator

print("\nValidating GOOG Strategy...\n")

validator = StrategyValidator(
    "Reports/GOOG_Report.csv"
)

validator.validate()