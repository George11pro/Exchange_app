class Currency:
    def __init__(self, id: int, code: str, full_name: str, sign: str):
        self.id = id
        self.code = code
        self.full_name = full_name
        self.sign = sign

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.full_name,
            "code": self.code,
            "sign": self.sign
        }


