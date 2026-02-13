from pydantic import BaseModel, Field
from typing import List, Optional


class PerfilCreate(BaseModel):
    """Crear nuevo perfil"""
    nombre: str = Field(..., example="Diego")
    idioma: str = Field(..., example="Español")
    calidad: str = Field(..., example="HD")


class PerfilUpdate(BaseModel):
    """Actualizar perfil"""
    nombre: Optional[str] = None
    idioma: Optional[str] = None
    calidad: Optional[str] = None


class PerfilResponse(BaseModel):
    """Respuesta de perfil"""
    id: int
    nombre: str
    idioma: str
    calidad: str


class MessageResponse(BaseModel):
    """Respuesta con mensaje"""
    mensaje: str
