from database.connector import get_db_connection
from database.dao import EXCHANGE_RATE_QUERY, CURRENCY_SELECT_BY_CODE
from utils.logger import logger

class ExchangeService:

    @staticmethod
    def convert(from_code: str, to_code: str, amount: float):
        try:
            with get_db_connection() as db:
                cursor = db.cursor()

            # Получаем ID базовой валюты
                cursor.execute(CURRENCY_SELECT_BY_CODE, (from_code,))
                base_currency = cursor.fetchone()
                if not base_currency:
                    logger.warning(f"Base currency not found: {from_code}")
                    return None

                # Получаем ID целевой валюты
                cursor.execute(CURRENCY_SELECT_BY_CODE, (to_code,))
                target_currency = cursor.fetchone()
                if not target_currency:
                    logger.warning(f"Target currency not found: {to_code}")
                    return None

                base_id = base_currency["id"]
                target_id = target_currency["id"]

                # Получаем курс
                cursor.execute(EXCHANGE_RATE_QUERY, (base_id, target_id))
                row = cursor.fetchone()
                if not row:
                    logger.warning(f"No exchange rate found from {from_code} to {to_code}")
                    return None

                rate = float(row["rate"])
                result = round(amount * rate, 4)
                return result

        except Exception as e:
            logger.exception("ExchangeService.convert() failed")
            raise RuntimeError(f"Database error: {e}")