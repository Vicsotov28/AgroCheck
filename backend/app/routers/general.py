from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def inicio():
    return {
        "mensaje": "Bienvenido a AgroCheck",
        "estado": "API funcionando correctamente",
        "version": "1.0.0"
    }


@router.get("/health")
def verificar_estado():
    return {
        "estado": "OK",
        "proyecto": "AgroCheck"
    }