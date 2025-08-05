from database.connector import get_db_connection
from database.models import Currency
from database.dao import CURRENCY_SELECT_ALL, CURRENCY_SELECT_BY_CODE
from utils.logger import logger

class CurrencyService:

    @staticmethod
    def get_all_currencies():
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(CURRENCY_SELECT_ALL)
                rows = cursor.fetchall()
                return [Currency(*row).to_dict() for row in rows]
        except Exception as e:
            logger.exception("Failed to fetch all currencies")
            raise RuntimeError(f"Database error: {e}")

    @staticmethod
    def get_currency_by_code(code: str):
        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(CURRENCY_SELECT_BY_CODE, (code,))
                row = cursor.fetchone()
                if row:
                    return Currency(*row).to_dict()
                return None
        except Exception as e:
            logger.exception(f"Failed to fetch currency by code: {code}")
            raise RuntimeError(f"Database error: {e}")