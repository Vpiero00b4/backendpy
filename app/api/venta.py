from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import requests

router = APIRouter(prefix="/api/venta", tags=["venta"])

# --- Schemas ---
class ItemVenta(BaseModel):
    libro_id: int
    cantidad: int

class VentaCreate(BaseModel):
    cliente_email: str
    items: List[ItemVenta]

class ItemVentaResponse(BaseModel):
    libro_id: int
    cantidad: int
    precio_unitario: float

class VentaResponse(BaseModel):
    id: int
    cliente_email: str
    total: float
    items: List[ItemVentaResponse]

# --- Variables en memoria ---
ventas_historial = []
stock_libros = {}  # libro_id -> stock actual
id_venta_counter = 1

# --- Funciones auxiliares ---
def cargar_stock():
    """Carga el stock inicial desde Kardex"""
    global stock_libros
    try:
        resp = requests.get("https://localhost:7143/Kardex", verify=False)
        kardex = resp.json()
        stock_libros = {k["idLibro"]: k["stock"] for k in kardex}
    except Exception as e:
        print("⚠️ Error cargando Kardex:", e)
        stock_libros = {}

def obtener_precio(libro_id: int) -> float:
    """Obtiene precio de un libro desde /Precio"""
    try:
        resp = requests.get("https://localhost:7143/Precio", verify=False)
        precios = resp.json()
        precio_info = next((p for p in precios if p["idLibro"] == libro_id), None)
        if precio_info:
            return float(precio_info.get("precioVenta", 0))
    except Exception as e:
        print("⚠️ Error obteniendo precio:", e)
    return 0.0

# --- Endpoints ---
@router.post("/procesar", response_model=VentaResponse)
def procesar_venta(venta: VentaCreate):
    global id_venta_counter

    # Cargar stock si está vacío
    if not stock_libros:
        cargar_stock()

    total = 0
    items_respuesta = []

    for item in venta.items:
        stock_actual = stock_libros.get(item.libro_id, 0)
        if item.cantidad > stock_actual:
            raise HTTPException(
                status_code=400,
                detail=f"No hay suficiente stock del libro {item.libro_id} (disponible: {stock_actual})"
            )

        # Descontar stock
        stock_libros[item.libro_id] -= item.cantidad

        # Obtener precio
        precio_unitario = obtener_precio(item.libro_id)
        subtotal = item.cantidad * precio_unitario
        total += subtotal

        items_respuesta.append(ItemVentaResponse(
            libro_id=item.libro_id,
            cantidad=item.cantidad,
            precio_unitario=precio_unitario
        ))

    venta_resp = VentaResponse(
        id=id_venta_counter,
        cliente_email=venta.cliente_email,
        total=total,
        items=items_respuesta
    )

    ventas_historial.append(venta_resp)
    id_venta_counter += 1

    return venta_resp
