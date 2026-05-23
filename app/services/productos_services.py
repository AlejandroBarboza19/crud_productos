from sqlalchemy.orm import Session 
from app.models.productos_models import Productos
from app.schemas.productos_schemas import ProductoCreate

def crear_producto(db: Session, producto:ProductoCreate):
    
    nuevo_producto = Productos(
        nombre=producto.nombre,
        precio=producto.precio
    )
    
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    
    return nuevo_producto

def leer_todo(db: Session):
    return db.query(Productos).all()

def leer_id(db: Session, producto_id: int):
    return db.query(Productos).filter(
        Productos.id == producto_id
    ).first()
    

def actualizar_producto(
    db:Session,
    producto_id:int,
    datos_nuevos:ProductoCreate
    ):
    
    producto = leer_id(db,producto_id)
    if not producto:
        return None 
    
    producto.nombre = datos_nuevos.nombre
    producto.precio = datos_nuevos.precio
    
    db.commit()
    db.refresh(producto)
    
    return producto

def eliminar_todo(db: Session):
    prodcutos_eliminados = db.query(Productos).delete()
    db.commit()
    
    return f"Se han eliminado un total de {prodcutos_eliminados} productos"

def eliminar_id(db: Session, producto_id: int):
    producto = leer_id(db, producto_id)
    if not producto:
        return None
    
    db.delete(producto)
    db.commit()

    return producto