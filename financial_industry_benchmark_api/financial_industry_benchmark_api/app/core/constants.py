SUPPORTED_EXTENSIONS = {".xlsx", ".xls"}
MAX_UPLOAD_SIZE_BYTES = 50 * 1024 * 1024
MIN_MAPPING_CONFIDENCE = 80.0
MIN_METRIC_COVERAGE = 60.0

FIELD_ALIASES = {
    "revenue": ["revenue", "sales", "net sales", "total sales", "turnover", "operating revenue"],
    "ebitda": ["ebitda", "adjusted ebitda"],
    "gross_profit": ["gross profit"],
    "net_income": ["net income", "net profit", "profit after tax", "pat"],
    "total_debt": ["total debt", "gross debt", "borrowings", "total borrowings"],
    "net_debt": ["net debt"],
    "current_assets": ["current assets", "total current assets"],
    "inventory": ["inventory", "inventories", "stock"],
    "current_liabilities": ["current liabilities", "total current liabilities"],
    "free_cash_flow": ["free cash flow", "fcf", "unlevered free cash flow"],
    "enterprise_value": ["enterprise value", "ev"],
    "market_capitalization": ["market capitalization", "market cap", "equity value"],
    "shareholders_equity": ["shareholders equity", "shareholder equity", "total equity", "book value"],
}
