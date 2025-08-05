from api.request_dto import parse_request, ExchangeRequestDTO
from api.response_dto import (
    json_ok,
    json_not_found,
    json_bad_request,
    json_error,
    make_response
)
from services.currency import CurrencyService
from services.exchange import ExchangeService
from utils.logger import logger


def handle_request(env, start_response):
    method = env['REQUEST_METHOD']
    path = env['PATH_INFO']
    path = path.rstrip("/").lower()

    logger.info(f"REQUEST: {method} {path}")

    try:
        # GET /currencies
        if path == "/currencies" and method == "GET":
            currencies = CurrencyService.get_all_currencies()
            status_code, headers, body = json_ok(currencies)

        # GET /currency/<code>
        elif path.startswith("/currency/") and method == "GET":
            parts = path.strip("/").split("/")
            if len(parts) != 2 or not parts[1]:
                status_code, headers, body = json_bad_request("Currency code missing")
            else:
                code = parts[1].upper()
                currency = CurrencyService.get_currency_by_code(code)
                if currency:
                    status_code, headers, body = json_ok(currency)
                else:
                    status_code, headers, body = json_not_found("Currency not found")

        # POST /exchange
        elif path == "/exchange" and method == "POST":
            data = parse_request(env)
            if not data:
                status_code, headers, body = json_bad_request("Invalid or empty JSON")
            else:
                try:
                    dto = ExchangeRequestDTO.from_dict(data)
                    result = ExchangeService.convert(
                        dto.from_currency, dto.to_currency, dto.amount
                    )

                    if result is None:
                        status_code, headers, body = json_not_found("Exchange rate not found")
                    else:
                        rate = round(result / dto.amount, 6)
                        response_data = {
                            "from": dto.from_currency,
                            "to": dto.to_currency,
                            "amount": dto.amount,
                            "rate": rate,
                            "result": result
                        }
                        status_code, headers, body = json_ok(response_data)

                except ValueError as ve:
                    status_code, headers, body = json_bad_request(str(ve))

        # 405 Method Not Allowed
        elif path in ["/currencies", "/exchange"] and method not in ("GET", "POST"):
            status_code, headers, body = make_response({"error": "Method Not Allowed"}, 405)

        # 404 Not Found
        else:
            status_code, headers, body = json_not_found("Route not found")

    except Exception as e:
        logger.exception("Unexpected server error")
        status_code, headers, body = json_error(f"Unexpected error: {str(e)}")

    # Формируем WSGI-ответ
    status_phrase = {
        200: "OK",
        201: "Created",
        400: "Bad Request",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error"
    }.get(status_code, "Unknown Status")

    start_response(f"{status_code} {status_phrase}", headers)
    return [body.encode("utf-8")]
