from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.producto_repository import ProductoRepository
from app.schemas.producto import ProductoCreate, ProductoResponse, ProductoUpdate
from app.services.producto_service import ProductoService

router = APIRouter(prefix="/productos", tags=["Productos"])


def get_service(db: Session = Depends(get_db)) -> ProductoService:
    return ProductoService(ProductoRepository(db))


@router.post("/", response_model=ProductoResponse, status_code=201, summary="Crear un producto")
def create_producto(producto: ProductoCreate, service: ProductoService = Depends(get_service)):
    return service.create_producto(producto)


@router.get("/", response_model=list[ProductoResponse], summary="Listar todos los productos")
def read_productos(service: ProductoService = Depends(get_service)):
    return service.list_productos()


@router.get("/{producto_id}", response_model=ProductoResponse, summary="Obtener un producto por id")
def read_producto(producto_id: int, service: ProductoService = Depends(get_service)):
    return service.get_producto(producto_id)


@router.put("/{producto_id}", response_model=ProductoResponse, summary="Actualizar un producto")
def update_producto(producto_id: int, producto: ProductoUpdate, service: ProductoService = Depends(get_service)):
    return service.update_producto(producto_id, producto)


@router.delete("/{producto_id}", status_code=204, summary="Eliminar un producto")
def delete_producto(producto_id: int, service: ProductoService = Depends(get_service)):
    service.delete_producto(producto_id)
