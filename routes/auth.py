from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Lista temporal para simular base de datos de usuarios
usuarios_db = []

class CredencialesLogin(BaseModel):
    correo: str
    contraseña: str

class CredencialesRegister(BaseModel):
    correo: str
    contraseña: str

@router.post("/register")
def registrar_usuario(datos: CredencialesRegister):
    # Verificar si el correo ya existe
    if any(usuario["correo"] == datos.correo for usuario in usuarios_db):
        return {
            "mensaje": "El correo ya está registrado",
            "correo": datos.correo
        }
    
    # Agregar el nuevo usuario
    nuevo_usuario = {"correo": datos.correo, "contraseña": datos.contraseña}
    usuarios_db.append(nuevo_usuario)
    
    return {
        "mensaje": "¡Registro exitoso!",
        "correo": datos.correo
    }

@router.post("/login")
def iniciar_sesion(datos: CredencialesLogin):
    # Buscar el usuario
    usuario = next((u for u in usuarios_db if u["correo"] == datos.correo), None)
    
    if usuario and usuario["contraseña"] == datos.contraseña:
        return {
            "mensaje": "¡Inicio de sesión exitoso!",
            "correo": datos.correo
        }
    
    return {
        "mensaje": "Correo o contraseña incorrectos",
        "error": True
    }
