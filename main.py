from fastapi import FastAPI
from datetime import datetime
from routes.servicios import router as router_servicios
from routes.auth import router as router_auth
from routes.mascotas import router as router_mascotas

app = FastAPI()

# Incluir los routers
app.include_router(router_servicios)
app.include_router(router_auth)
app.include_router(router_mascotas)

@app.get("/")
def saludar():
    return {"mensaje": "¡Hola! Bienvenido a mi API"}

@app.get("/bienvenido/{nombre}")
def saludar_persona(nombre: str):
    return {"mensaje": f"Hola {nombre}, ¡qué bueno verte por aquí!"}

@app.get("/fecha")
def dame_la_hora():
    ahora = datetime.now()
    return {
        "fecha": ahora.strftime("%Y-%m-%d"),
        "hora": ahora.strftime("%H:%M:%S"),
        "iso": ahora.isoformat()
    }


