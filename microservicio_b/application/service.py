from fastapi import HTTPException

cuentas = []


def crear_cuenta(metodo_pago: str, historial_facturas: list, fecha_proximo_pago: str):
    cuenta = {
        "id": len(cuentas) + 1,
        "metodoPagoPredeterminado": metodo_pago,
        "historialFacturas": historial_facturas if historial_facturas else [],
        "fechaProximoPago": fecha_proximo_pago
    }
    cuentas.append(cuenta)
    return cuenta


def listar_cuentas():
    return cuentas


def obtener_cuenta(cuenta_id: int):
    for cuenta in cuentas:
        if cuenta["id"] == cuenta_id:
            return cuenta
    raise HTTPException(status_code=404, detail=f"Cuenta {cuenta_id} no encontrada")


def actualizar_cuenta(cuenta_id: int, metodo_pago=None, historial_facturas=None, fecha_proximo_pago=None):
    cuenta = obtener_cuenta(cuenta_id)
    if metodo_pago:
        cuenta["metodoPagoPredeterminado"] = metodo_pago
    if historial_facturas is not None:
        cuenta["historialFacturas"] = historial_facturas
    if fecha_proximo_pago:
        cuenta["fechaProximoPago"] = fecha_proximo_pago
    return cuenta


def eliminar_cuenta(cuenta_id: int):
    for i, cuenta in enumerate(cuentas):
        if cuenta["id"] == cuenta_id:
            cuentas.pop(i)
            return {"mensaje": f"Cuenta {cuenta_id} eliminada"}
    raise HTTPException(status_code=404, detail=f"Cuenta {cuenta_id} no encontrada")
