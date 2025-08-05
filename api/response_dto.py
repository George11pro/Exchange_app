import json

class ExchangeResponseDTO:
    def __init__(self, result: float, rate: float):
        self.result = result
        self.rate = rate

    def to_dict(self):
        return {
            "result": self.result,
            "rate": self.rate
        }

    def __repr__(self):
        return f"<ExchangeResponseDTO(result={self.result}, rate={self.rate})>"
def make_response(data, status: int = 200):
    if not isinstance(data, str):
        body = json.dumps(data)
    else:
        body = data
    headers = [
        ('Content-Type', 'application/json'),
        ('Content-Length', str(len(body)))
    ]
    return status, headers, body

def json_ok(data):
    return make_response(data, 200)

def json_created(message="Created"):
    return make_response({"message": message}, 201)

def json_bad_request(message="Bad request"):
    return make_response({"error": message}, 400)

def json_not_found(message="Not found"):
    return make_response({"error": message}, 404)

def json_error(message="Internal server error"):
    return make_response({"error": message}, 500)


# POST /exchange
# Content-Type: application/json
#
# {
#   "from": "USD",
#   "to": "EUR",
#   "amount": 100
# }


# Пример ответа:
#     json
#     Копировать
#     Редактировать
#     {
#       "from": "USD",
#       "to": "EUR",
#       "amount": 100,
#       "rate": 0.91,
#       "result": 91.0
#     }