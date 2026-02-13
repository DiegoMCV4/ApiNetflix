from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from application.service import (
    crear_perfil, listar_perfiles, obtener_perfil, 
    actualizar_perfil, eliminar_perfil
)
from domain.schemas import PerfilCreate, PerfilResponse, PerfilUpdate, MessageResponse
from typing import List

app = FastAPI(
    title="Microservicio A - Perfiles Netflix",
    description="CRUD básico de perfiles: nombre, idioma, calidad",
    version="1.0.0"
)
templates = Jinja2Templates(directory="templates")


@app.get("/", include_in_schema=False)
def pantalla(request: Request):
    return templates.TemplateResponse("a.html", {
        "request": request,
        "perfiles": listar_perfiles()
    })


@app.post("/perfiles", response_model=PerfilResponse, status_code=201)
def crear(nombre: str, idioma: str, calidad: str):
    """Crear nuevo perfil"""
    return crear_perfil(nombre, idioma, calidad)


@app.get("/perfiles", response_model=List[PerfilResponse])
def listar():
    """Listar todos los perfiles"""
    return listar_perfiles()


@app.get("/perfiles/{perfil_id}", response_model=PerfilResponse)
def obtener(perfil_id: int):
    """Obtener perfil por ID"""
    return obtener_perfil(perfil_id)


@app.put("/perfiles/{perfil_id}", response_model=PerfilResponse)
def actualizar(perfil_id: int, nombre: str = None, idioma: str = None, calidad: str = None):
    """Actualizar perfil"""
    return actualizar_perfil(perfil_id, nombre, idioma, calidad)


@app.delete("/perfiles/{perfil_id}", response_model=MessageResponse)
def eliminar(perfil_id: int):
    """Eliminar perfil"""
    return eliminar_perfil(perfil_id)
