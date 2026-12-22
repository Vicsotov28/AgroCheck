from fastapi import FastAPI
from app.routers import general

# Crear la aplicación principal de AgroCheck
app = FastAPI(
    title="AgroCheck API",
    description="API para trazabilidad alimentaria y monitoreo de riesgos ambientales.",
    version="1.0.0"
)

# Registrar las rutas generales
app.include_router(general.router)