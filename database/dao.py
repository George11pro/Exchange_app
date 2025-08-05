# ================================
# SQL-запросы к таблице currencies
# ================================

CURRENCY_SELECT_ALL = """
SELECT id, code, full_name, sign
FROM currencies
"""

CURRENCY_SELECT_BY_CODE = """
SELECT id, code, full_name, sign
FROM currencies
WHERE code = ?
"""

# ================================
# SQL-запрос к таблице exchange_rates
# ================================

EXCHANGE_RATE_QUERY = """
SELECT rate
FROM exchange_rates
WHERE base_currency_id = ? AND target_currency_id = ?
"""