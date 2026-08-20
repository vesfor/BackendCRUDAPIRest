from fastapi import FastAPI

from app.database import Base, engine
from app.routers import producto

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BackendCRUDAPIRest",
    description="API REST para la gestión de productos, construida con FastAPI.",
    version="1.0.0",
    openapi_tags=[
        {"name": "Productos", "description": "Operaciones CRUD sobre productos."},
    ],
)

app.include_router(producto.router)
