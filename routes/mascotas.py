from fastapi import APIRouter
from pydantic import BaseModel
from routes.servicios import servicios_db

router = APIRouter()

# Lista para almacenar mascotas registradas por usuario
mascotas_db = []

class RegistroMascota(BaseModel):
    correo: str
    nombre_mascota: str
    tipo_servicio: str
    fecha: str

@router.post("/registrar-mascota")
def registrar_mascota(datos: RegistroMascota):
    """Registra una mascota con su servicio para un dueño"""
    # Validar que el tipo de servicio existe
    servicio = next((s for s in servicios_db if s["nombre"] == datos.tipo_servicio), None)
    
    if not servicio:
        return {
            "error": True,
            "mensaje": f"El servicio '{datos.tipo_servicio}' no existe"
        }
    
    # Crear el registro de mascota
    registro = {
        "correo": datos.correo,
        "nombre_mascota": datos.nombre_mascota,
        "tipo_servicio": datos.tipo_servicio,
        "fecha": datos.fecha,
        "precio": servicio["precio"]
    }
    
    mascotas_db.append(registro)
    
    return {
        "mensaje": "¡Mascota registrada exitosamente!",
        "datos": registro
    }

@router.get("/mascotas/{correo}")
def listar_mascotas_usuario(correo: str):
    """Lista todas las mascotas y servicios registrados para un correo"""
    mascotas_usuario = [m for m in mascotas_db if m["correo"] == correo]
    
    if not mascotas_usuario:
        return {
            "correo": correo,
            "mascotas": [],
            "mensaje": "No hay mascotas registradas para este usuario"
        }
    
    return {
        "correo": correo,
        "cantidad_mascotas": len(mascotas_usuario),
        "mascotas": mascotas_usuario
    }

@router.get("/reporte/{correo}")
def reporte_usuario(correo: str):
    """Genera un reporte de servicios y gasto total de un usuario"""
    mascotas_usuario = [m for m in mascotas_db if m["correo"] == correo]
    
    if not mascotas_usuario:
        return {
            "correo": correo,
            "servicios_registrados": 0,
            "servicios": [],
            "gasto_total": 0,
            "mensaje": "No hay registros para este usuario"
        }
    
    # Contar servicios y calcular gasto total
    total_gasto = sum(m["precio"] for m in mascotas_usuario)
    servicios_lista = [
        {
            "mascota": m["nombre_mascota"],
            "servicio": m["tipo_servicio"],
            "fecha": m["fecha"],
            "precio": m["precio"]
        }
        for m in mascotas_usuario
    ]
    
    return {
        "correo": correo,
        "servicios_registrados": len(mascotas_usuario),
        "servicios": servicios_lista,
        "gasto_total": total_gasto
    }
