from pydantic import BaseModel, Field
from typing import Optional


class ProveedorBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100, example="Proveedor S.A.")
    email: str = Field(..., pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", example="contacto@proveedor.com")
    telefono: str = Field(..., min_length=7, max_length=20, example="12345678")
    activo: bool = True


class ProveedorCreate(ProveedorBase):
    pass


class ProveedorUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=3, max_length=100)
    email: Optional[str] = Field(None, pattern=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    telefono: Optional[str] = Field(None, min_length=7, max_length=20)
    activo: Optional[bool] = None


class ProveedorRead(ProveedorBase):
    id: int
