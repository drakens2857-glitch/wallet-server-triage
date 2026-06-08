TOKEN = "securewallet-2026"

def validate_token(headers):

    token = headers.get("X-API-KEY")

    return token == TOKEN