from fastapi import FastAPI
from app.api import venta

app = FastAPI(title="Backend Ventas Práctica")

# Incluir router de ventas
app.include_router(venta.router)

@app.get("/")
def root():
    return {"message": "Servidor funcionando!"}

@app.get("/ventas/historial")
def historial():
    """Devuelve todas las ventas realizadas (memoria)"""
    return venta.ventas_historial
