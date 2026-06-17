from pydantic import BaseModel, EmailStr, Field
from pydantic.config import ConfigDict


class LoginRequest(BaseModel):
    correo: EmailStr
    contrasena: str

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "correo": "admin@epp.com",
                "contrasena": "admin123",
            }
        }
    )


class RefreshRequest(BaseModel):
    refresh_token: str


class UsuarioEnToken(BaseModel):
    id_usuario: int
    nombre: str
    apelido: str
    correo: str
    rol: str
    permisos: list[str]

    model_config = ConfigDict(from_attributes=True)


class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    usuario: UsuarioEnToken


class RefreshResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
