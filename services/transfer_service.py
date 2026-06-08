from repositories.account_repository import load_accounts, save_accounts
from utils.validators import validate_amount
from utils.locks import transaction_lock


def transfer_money(origin, destiny, amount):

    validate_amount(amount)

    with transaction_lock:

        db = load_accounts()

        # Verificar existencia de cuentas
        if origin not in db:
            raise Exception("Cuenta origen no encontrada")

        if destiny not in db:
            raise Exception("Cuenta destino no encontrada")

        # Validar estado de ambas cuentas
        if db[origin]["estado"] != "ACTIVA":
            raise Exception("Cuenta origen no activa")

        if db[destiny]["estado"] != "ACTIVA":
            raise Exception("Cuenta destino no activa")

        # Validar fondos
        if db[origin]["saldo"] < amount:
            raise Exception("Fondos insuficientes")

        # Transferencia
        db[origin]["saldo"] -= amount
        db[destiny]["saldo"] += amount

        # Historial
        db[origin]["historial"].append({
            "tipo": "DEBITO",
            "monto": amount,
            "target": destiny
        })

        db[destiny]["historial"].append({
            "tipo": "CREDITO",
            "monto": amount,
            "target": origin
        })

        save_accounts(db)

        return {
            "status": "SUCCESS",
            "message": "Transferencia procesada"
        }