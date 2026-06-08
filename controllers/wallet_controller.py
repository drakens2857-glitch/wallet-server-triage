from services.transfer_service import transfer_money


def process_transfer(payload):

    origin = payload.get("desde")
    destiny = payload.get("hacia")
    amount = payload.get("monto")

    return transfer_money(
        origin,
        destiny,
        amount
    )