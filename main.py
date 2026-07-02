"""
=========================================================
Professional Backtesting Framework

Main Controller

Author  : Amit Kumar
=========================================================
"""

import os
import pandas as pd

from config import (
    STOCKS,
    REPORT_FOLDER
)

from download_data import download_all
from backtester import Backtester
from report_generator import format_summary


def main():

    print("\n")
    print("=" * 70)
    print(" PROFESSIONAL BACKTESTING FRAMEWORK ")
    print("=" * 70)

    # ---------------------------------
    # Step-1 Download latest data
    # ---------------------------------

    download_all()

    # ---------------------------------
    # Step-2 Run Backtest
    # ---------------------------------

    summary = []

    print("\n")
    print("=" * 70)
    print(" RUNNING BACKTEST ")
    print("=" * 70)

    for ticker in STOCKS:

        try:

            bt = Backtester(ticker)

            result = bt.run()

            summary.append(result)

        except Exception as e:

            print(f"{ticker} : {e}")

    # ---------------------------------
    # Step-3 Create Summary Report
    # ---------------------------------

    if len(summary):

        os.makedirs(REPORT_FOLDER, exist_ok=True)

        summary_df = pd.DataFrame(summary)

        summary_file = os.path.join(
            REPORT_FOLDER,
            "Summary.xlsx"
        )

        summary_df.to_excel(
            summary_file,
            index=False
        )

        format_summary(summary_file)

        print("\n")
        print("=" * 70)
        print(" SUMMARY REPORT CREATED ")
        print("=" * 70)

        print(summary_df)

    print("\n")
    print("=" * 70)
    print(" BACKTEST COMPLETED SUCCESSFULLY ")
    print("=" * 70)


if __name__ == "__main__":

    main()