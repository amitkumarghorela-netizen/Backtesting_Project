import os
import pandas as pd
import yfinance as yf
from tqdm import tqdm

from config import *

os.makedirs(DATA_FOLDER, exist_ok=True)

print("=" * 60)
print("Historical Data Downloader")
print("=" * 60)

for ticker in tqdm(STOCKS):

    file_path = os.path.join(DATA_FOLDER, f"{ticker}.csv")

    try:

        df = yf.download(
            ticker,
            start=START_DATE,
            end=END_DATE,
            interval=INTERVAL,
            auto_adjust=False,
            progress=False
        )

        if df.empty:
            print(f"No data found for {ticker}")
            continue

        # Remove MultiIndex columns if present
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df.reset_index(inplace=True)

        df.to_csv(file_path, index=False)

    except Exception as e:
        print(f"{ticker} : {e}")

print("\nDownload Completed Successfully.")