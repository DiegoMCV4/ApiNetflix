from fastapi import HTTPException

perfiles = []


def crear_perfil(nombre, idioma, calidad):
    perfil = {
        "id": len(perfiles) + 1,
        "nombre": nombre,
        "idioma": idioma,
        "calidad": calidad
    }
    perfiles.append(perfil)
    return perfil


def listar_perfiles():
    return perfiles


def obtener_perfil(perfil_id: int):
    for perfil in perfiles:
        if perfil["id"] == perfil_id:
            return perfil
    raise HTTPException(status_code=404, detail=f"Perfil {perfil_id} no encontrado")


def actualizar_perfil(perfil_id: int, nombre=None, idioma=None, calidad=None):
    perfil = obtener_perfil(perfil_id)
    if nombre:
        perfil["nombre"] = nombre
    if idioma:
        perfil["idioma"] = idioma
    if calidad:
        perfil["calidad"] = calidad
    return perfil


def eliminar_perfil(perfil_id: int):
    for i, perfil in enumerate(perfiles):
        if perfil["id"] == perfil_id:
            perfiles.pop(i)
            return {"mensaje": f"Perfil {perfil_id} eliminado"}
    raise HTTPException(status_code=404, detail=f"Perfil {perfil_id} no encontrado")
