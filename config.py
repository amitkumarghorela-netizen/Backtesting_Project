# ==========================================
# PROJECT CONFIGURATION
# ==========================================

# ==========================================
# FOLDERS
# ==========================================

DATA_FOLDER = "Data"
REPORT_FOLDER = "Reports"
LOG_FOLDER = "Logs"

# ==========================================
# STOCK LIST
# ==========================================

STOCKS = [
    "GOOG",
    "GOOGL",
    "AAPL",
    "MSFT",
    "NVDA",
    "AMZN",
    "META",
    "TSLA"
]

# ==========================================
# DOWNLOAD SETTINGS
# ==========================================

START_DATE = "2000-01-01"
INTERVAL = "1d"
AUTO_ADJUST = False

RETRY_COUNT = 3
TIMEOUT = 30

# ==========================================
# STRATEGY
# ==========================================

ACTIVE_STRATEGY = "dynamic_drawdown"

# Available Strategies
# normal_sip
# dynamic_drawdown

# ==========================================
# SIP SETTINGS
# ==========================================

BASE_SIP = 10000

STEP_INCREASE = 5000

DRAWDOWN_STEP = 5

PRICE_COLUMN = "Adj Close"

# ==========================================
# OPTIONAL SETTINGS
# ==========================================

USE_MAX_SIP = False
MAX_SIP = 30000

# ==========================================
# REPORT SETTINGS
# ==========================================

SAVE_TRANSACTION_REPORT = True

SAVE_SUMMARY_REPORT = True

GENERATE_CHARTS = True

# ==========================================
# LOGGING
# ==========================================

ENABLE_LOGGING = True

LOG_LEVEL = "INFO"