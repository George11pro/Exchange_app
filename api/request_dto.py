import json

class ExchangeRequestDTO:
    def __init__(self, from_currency: str, to_currency: str, amount: float):
        self.from_currency = from_currency
        self.to_currency = to_currency
        self.amount = amount

    def __repr__(self):
        return (f"<ExchangeRequestDTO(from_currency={self.from_currency}, "
                f"to_currency={self.to_currency}, amount={self.amount})>")

    @staticmethod
    def from_dict(data: dict):
        if not isinstance(data, dict):
            raise ValueError("Invalid input: must be a JSON object")

        from_currency = data.get("from", "").strip().upper()
        to_currency = data.get("to", "").strip().upper()
        amount = data.get("amount")

        if not from_currency or len(from_currency) != 3:
            raise ValueError("Field 'from' must be a 3-letter currency code")
        if not to_currency or len(to_currency) != 3:
            raise ValueError("Field 'to' must be a 3-letter currency code")

        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError("Amount must be a positive number")
        except (TypeError, ValueError):
            raise ValueError("Field 'amount' must be a valid positive number")

        return ExchangeRequestDTO(from_currency, to_currency, amount)


def parse_request(env):
    try:
        request_body_size = int(env.get('CONTENT_LENGTH', 0))
    except (ValueError, TypeError):
        request_body_size = 0

    # Читаем тело запроса, если оно есть
    request_body = env['wsgi.input'].read(request_body_size).decode('utf-8') if request_body_size > 0 else ""

    if not request_body.strip():
        return None  # Пустое тело запроса

    try:
        return json.loads(request_body)
    except json.JSONDecodeError:
        return None  # Некорректный JSON

