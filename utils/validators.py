def validate_amount(amount):

    if not isinstance(amount, (int, float)):
        raise ValueError("Monto inválido")

    if amount <= 0:
        raise ValueError("Monto debe ser positivo")

    if amount > 100000000:
        raise ValueError("Monto demasiado grande")

    return True