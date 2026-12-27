from pydantic import BaseModel, ConfigDict, Field


class ProductoCrear(BaseModel):
    nombre: str = Field(min_length=1)
    precio: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)
    stock_minimo: int = Field(default=5, ge=0)


class ProductoRespuesta(ProductoCrear):
    id: int

    model_config = ConfigDict(from_attributes=True)