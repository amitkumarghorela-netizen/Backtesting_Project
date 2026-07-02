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
    "AAPL",
    "MSFT",
    "NVDA",
    "AMZN",
    "META",
    "TSLA"
]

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

MAX_SIP = 30000
USE_MAX_SIP = False