from sqlalchemy.orm import Session

from app.models.producto import Producto
from app.schemas.producto import ProductoCreate, ProductoUpdate


class ProductoRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self) -> list[Producto]:
        return self.db.query(Producto).all()

    def get(self, producto_id: int) -> Producto | None:
        return self.db.query(Producto).filter(Producto.id == producto_id).first()

    def create(self, producto: ProductoCreate) -> Producto:
        db_item = Producto(**producto.model_dump())
        self.db.add(db_item)
        self.db.commit()
        self.db.refresh(db_item)
        return db_item

    def update(self, db_item: Producto, producto: ProductoUpdate) -> Producto:
        for key, value in producto.model_dump().items():
            setattr(db_item, key, value)
        self.db.commit()
        self.db.refresh(db_item)
        return db_item

    def delete(self, db_item: Producto) -> None:
        self.db.delete(db_item)
        self.db.commit()
