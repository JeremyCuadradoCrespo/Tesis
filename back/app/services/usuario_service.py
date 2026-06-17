from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories import usuario_repository
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.core.security import hash_password


def get_all(db: Session, skip: int = 0, limit: int = 100) -> list[UsuarioResponse]:
    usuarios = usuario_repository.get_all(db, skip=skip, limit=limit)
    return [UsuarioResponse.model_validate(u) for u in usuarios]


def get_by_id(db: Session, id_usuario: int) -> UsuarioResponse:
    usuario = usuario_repository.get_by_id(db, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado"
        )
    return UsuarioResponse.model_validate(usuario)


def create(db: Session, data: UsuarioCreate) -> UsuarioResponse:
    existing = usuario_repository.get_by_correo(db, data.correo)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya está registrado",
        )
    from app.models.usuario import Usuario
    from datetime import datetime

    usuario = Usuario(
        id_rol=data.id_rol,
        nombre=data.nombre,
        apelido=data.apelido,
        correo=data.correo,
        contrasena=hash_password(data.contrasena),
        fecha_creacion=datetime.utcnow(),
    )
    usuario = usuario_repository.create(db, usuario)
    return UsuarioResponse.model_validate(usuario)


def update(db: Session, id_usuario: int, data: dict) -> UsuarioResponse:
    usuario = usuario_repository.get_by_id(db, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado"
        )
    if "contrasena" in data:
        data["contrasena"] = hash_password(data["contrasena"])
    usuario = usuario_repository.update(db, usuario, data)
    return UsuarioResponse.model_validate(usuario)


def delete(db: Session, id_usuario: int) -> None:
    usuario = usuario_repository.get_by_id(db, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado"
        )
    usuario_repository.delete(db, usuario)
