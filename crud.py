from sqlalchemy.orm import Session
import models, schemas

def get_productos(db: Session):
    return db.query(models.Producto).all()

def get_producto(db: Session, producto_id: int):
    return db.query(models.Producto).filter(models.Producto.id == producto_id).first()

def create_producto(db: Session, producto: schemas.ProductoCreate):
    db_item = models.Producto(**producto.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_producto(db: Session, producto_id: int, producto: schemas.ProductoCreate):
    db_item = get_producto(db, producto_id)
    if db_item:
        for key, value in producto.model_dump().items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
    return db_item

def delete_producto(db: Session, producto_id: int):
    db_item = get_producto(db, producto_id)
    if db_item:
        db.delete(db_item)
        db.commit()
    return db_item