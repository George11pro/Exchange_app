# Валидация данных
def validate_currency_data(data: dict) -> (bool, str):
    if not isinstance(data, dict):
        return False, "Invalid data format"

    required_fields = ['code', 'name', 'rate_to_base']
    for field in required_fields:
        if field not in data:
            return False, f"Missing field: {field}"

    code = data['code']
    name = data['name']
    rate = data['rate_to_base']

    if not isinstance(code, str) or len(code) != 3:
        return False, "Currency code must be a 3-letter string"

    if not isinstance(name, str) or not name.strip():
        return False, "Currency name must be a non-empty string"

    try:
        rate = float(rate)
        if rate <= 0:
            return False, "Rate must be a positive number"
    except (TypeError, ValueError):
        return False, "Invalid rate format"

    return True, ""