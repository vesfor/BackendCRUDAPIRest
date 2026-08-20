from pydantic import BaseModel, ConfigDict, Field


class ProductoBase(BaseModel):
    nombre: str = Field(..., examples=["Mouse inalámbrico"])
    descripcion: str = Field(..., examples=["Mouse ergonómico con receptor USB"])
    precio: float = Field(..., gt=0, examples=[25.5])


class ProductoCreate(ProductoBase):
    pass


class ProductoUpdate(ProductoBase):
    pass


class ProductoResponse(ProductoBase):
    id: int = Field(..., examples=[1])

    model_config = ConfigDict(from_attributes=True)
