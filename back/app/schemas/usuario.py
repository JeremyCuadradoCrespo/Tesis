from pydantic import BaseModel, EmailStr
from pydantic.config import ConfigDict
from datetime import datetime


class UsuarioBase(BaseModel):
    nombre: str
    apelido: str
    correo: EmailStr
    id_rol: int


class UsuarioCreate(UsuarioBase):
    contrasena: str


class UsuarioUpdate(BaseModel):
    nombre: str | None = None
    apelido: str | None = None
    correo: EmailStr | None = None
    id_rol: int | None = None
    contrasena: str | None = None


class UsuarioResponse(BaseModel):
    id_usuario: int
    id_rol: int
    nombre: str
    apelido: str
    correo: str
    fecha_creacion: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
