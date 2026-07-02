import os
import time
from datetime import datetime

import pandas as pd
import yfinance as yf
from tqdm import tqdm

from config import *

# ==========================================
# CREATE DATA FOLDER
# ==========================================

os.makedirs(DATA_FOLDER, exist_ok=True)

# ==========================================
# DOWNLOAD FUNCTION
# ==========================================

def download_stock(ticker: str):

    file_path = os.path.join(DATA_FOLDER, f"{ticker}.csv")

    retries = RETRY_COUNT

    while retries > 0:

        try:

            df = yf.download(

                ticker,

                start=START_DATE,

                end=datetime.today().strftime("%Y-%m-%d"),

                interval=INTERVAL,

                auto_adjust=AUTO_ADJUST,

                progress=False

            )

            if df.empty:

                print(f"❌ No Data : {ticker}")

                return

            if isinstance(df.columns, pd.MultiIndex):

                df.columns = df.columns.get_level_values(0)

            df.reset_index(inplace=True)

            df.to_csv(file_path, index=False)

            print(f"✅ {ticker} Saved")

            return

        except Exception as e:

            retries -= 1

            print(f"⚠ {ticker} Retry ({RETRY_COUNT-retries}/{RETRY_COUNT})")

            if retries == 0:

                print(f"❌ Failed : {ticker}")

                print(e)

            time.sleep(2)

# ==========================================
# DOWNLOAD ALL
# ==========================================

def download_all():

    print("=" * 60)

    print("Historical Data Downloader")

    print("=" * 60)

    for ticker in tqdm(STOCKS):

        download_stock(ticker)

    print()

    print("=" * 60)

    print("Download Completed Successfully")

    print("=" * 60)

# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    download_all()