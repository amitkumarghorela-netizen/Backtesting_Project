"""
=========================================================
Professional Backtesting Framework
Configuration File

Author  : Amit Kumar
Version : 1.1
=========================================================
"""

# =========================================================
# FOLDERS
# =========================================================

DATA_FOLDER = "Data"

REPORT_FOLDER = "Reports"

LOG_FOLDER = "Logs"

# =========================================================
# STOCKS
# =========================================================

STOCKS = [

    "GOOG",
    "GOOGL",
    "AAPL",
    "MSFT",
    "NVDA",
    "AMZN",
    "META",
    "TSLA",

]

# =========================================================
# DOWNLOAD SETTINGS
# =========================================================

START_DATE = "2004-01-01"

END_DATE = None

INTERVAL = "1d"

PRICE_COLUMN = "Adj Close"

# =========================================================
# ACTIVE STRATEGY
# =========================================================

ACTIVE_STRATEGY = "adaptive_sip"

# Available

# normal_sip
# dynamic_drawdown
# adaptive_sip

# =========================================================
# BASE SIP
# =========================================================

BASE_SIP = 10000

# Never invest below this amount

MINIMUM_SIP = 2500

# =========================================================
# BULL MARKET SETTINGS
# =========================================================

ENABLE_BULL_MODE = True

# Every new higher SIP price

# SIP = SIP × REDUCTION_FACTOR

REDUCTION_FACTOR = 0.50

# =========================================================
# BEAR MARKET SETTINGS
# =========================================================

ENABLE_BEAR_MODE = True

HIGH_WATER_MARK = True

DRAWDOWN_STEP = 5

STEP_INCREASE = 5000

# =========================================================
# RISK CONTROL
# =========================================================

USE_MAX_SIP = False

MAX_SIP = 50000

# =========================================================
# REPORT SETTINGS
# =========================================================

SAVE_TRANSACTION_REPORT = True

SAVE_SUMMARY_REPORT = True

SHOW_CONSOLE_SUMMARY = True

# =========================================================
# VALIDATOR
# =========================================================

SHOW_FIRST_TRANSACTIONS = 15

SHOW_LAST_TRANSACTIONS = 15