from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from application.service import (
    crear_cuenta, listar_cuentas, obtener_cuenta,
    actualizar_cuenta, eliminar_cuenta
)
from domain.schemas import CuentaCreate, CuentaResponse, CuentaUpdate, MessageResponse
from typing import List

app = FastAPI(
    title="Microservicio B - Pagos Netflix",
    description="CRUD de cuentas: método pago predeterminado, historial facturas, fecha próximo pago",
    version="1.0.0"
)
templates = Jinja2Templates(directory="templates")


@app.get("/", include_in_schema=False)
def pantalla(request: Request):
    return templates.TemplateResponse("b.html", {
        "request": request,
        "cuenta": {"cuentas": listar_cuentas()}
    })


@app.post("/cuentas", response_model=CuentaResponse, status_code=201)
def crear(metodoPagoPredeterminado: str, fechaProximoPago: str, historialFacturas: List[float] = None):
    """Crear nueva cuenta"""
    return crear_cuenta(metodoPagoPredeterminado, historialFacturas or [], fechaProximoPago)


@app.get("/cuentas", response_model=List[CuentaResponse])
def listar():
    """Listar todas las cuentas"""
    return listar_cuentas()


@app.get("/cuentas/{cuenta_id}", response_model=CuentaResponse)
def obtener(cuenta_id: int):
    """Obtener cuenta por ID"""
    return obtener_cuenta(cuenta_id)


@app.put("/cuentas/{cuenta_id}", response_model=CuentaResponse)
def actualizar(cuenta_id: int, metodoPagoPredeterminado: str = None, historialFacturas: List[float] = None, fechaProximoPago: str = None):
    """Actualizar cuenta"""
    return actualizar_cuenta(cuenta_id, metodoPagoPredeterminado, historialFacturas, fechaProximoPago)


@app.delete("/cuentas/{cuenta_id}", response_model=MessageResponse)
def eliminar(cuenta_id: int):
    """Eliminar cuenta"""
    return eliminar_cuenta(cuenta_id)
