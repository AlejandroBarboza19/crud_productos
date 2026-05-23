from fastapi import APIRouter, Depends, HTTPException
from app.schemas.productos_schemas import ProductoCreate, ProductoResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.productos_services import * 


productosrouter = APIRouter()

@productosrouter.post("/crear_producto", response_model=ProductoResponse)
def crear(producto: ProductoCreate, db: Session = Depends(get_db)):
    
    return crear_producto(db,producto)

@productosrouter.get("/ver_productos")
def leer_productos(db:Session = Depends(get_db)):
    return leer_todo(db)

@productosrouter.get("/{producto_id}")
def leer_producto_por_id(producto_id: int, db: Session = Depends(get_db)):
    
    return leer_id(db, producto_id)

@productosrouter.put("/{producto_id}")
def actualizar_producto_por_id(
    producto_id: int,
    datos_nuevos: ProductoCreate,
    db: Session = Depends(get_db)
):
    return actualizar_producto(db,producto_id,datos_nuevos)

@productosrouter.delete("/eliminar_todo")
def eliminar_todos_productos(db: Session = Depends(get_db)):
    return eliminar_todo(db)

@productosrouter.delete("/{producto_id}")
def eliminar_por_id(producto_id: int,db: Session = Depends(get_db)):
    return eliminar_id(db,producto_id)