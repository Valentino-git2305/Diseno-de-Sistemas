from typing import Optional

from pydantic import BaseModel, Field


class CategoriaBase(BaseModel):
    codigo: str = Field(..., pattern=r"^[A-Z]{3}-\d{2}$", examples=["RUE-01"])
    descripcion: str = Field(..., min_length=3, examples=["Ruedas y Cubiertas"])
    activo: bool = True


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(BaseModel):
    codigo: Optional[str] = Field(None, pattern=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(None, min_length=3)
    activo: Optional[bool] = None


class CategoriaRead(CategoriaBase):
    id: int
