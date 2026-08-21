from fastapi import HTTPException, status

from app.models.producto import Producto
from app.repositories.producto_repository import ProductoRepository
from app.schemas.producto import ProductoCreate, ProductoUpdate


class ProductoService:
    def __init__(self, repository: ProductoRepository):
        self.repository = repository

    def list_productos(self) -> list[Producto]:
        return self.repository.list()

    def get_producto(self, producto_id: int) -> Producto:
        producto = self.repository.get(producto_id)
        if not producto:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
        return producto

    def create_producto(self, producto: ProductoCreate) -> Producto:
        return self.repository.create(producto)

    def update_producto(self, producto_id: int, producto: ProductoUpdate) -> Producto:
        db_item = self.get_producto(producto_id)
        return self.repository.update(db_item, producto)

    def delete_producto(self, producto_id: int) -> None:
        db_item = self.get_producto(producto_id)
        self.repository.delete(db_item)
