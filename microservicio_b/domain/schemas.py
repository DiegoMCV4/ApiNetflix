from pydantic import BaseModel, Field
from typing import List, Optional


class CuentaCreate(BaseModel):
    """Crear nueva cuenta"""
    metodoPagoPredeterminado: str = Field(..., example="Tarjeta")
    historialFacturas: List[float] = Field(default_factory=list, example=[15.99])
    fechaProximoPago: str = Field(..., example="2026-03-01")


class CuentaUpdate(BaseModel):
    """Actualizar cuenta"""
    metodoPagoPredeterminado: Optional[str] = None
    historialFacturas: Optional[List[float]] = None
    fechaProximoPago: Optional[str] = None


class CuentaResponse(BaseModel):
    """Respuesta de cuenta"""
    id: int
    metodoPagoPredeterminado: str
    historialFacturas: List[float]
    fechaProximoPago: str


class MessageResponse(BaseModel):
    """Respuesta con mensaje"""
    mensaje: str
