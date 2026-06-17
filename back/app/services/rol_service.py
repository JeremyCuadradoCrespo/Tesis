from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories import rol_repository
from app.schemas.rol import RolCreate, RolUpdate, RolResponse


def get_all(db: Session, skip: int = 0, limit: int = 100) -> list[RolResponse]:
    roles = rol_repository.get_all(db, skip=skip, limit=limit)
    return [RolResponse.model_validate(r) for r in roles]


def get_by_id(db: Session, id_rol: int) -> RolResponse:
    rol = rol_repository.get_by_id(db, id_rol)
    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Rol no encontrado"
        )
    return RolResponse.model_validate(rol)


def create(db: Session, data: RolCreate) -> RolResponse:
    from app.models.rol import Rol

    rol = Rol(nombre_rol=data.nombre_rol, descripcion=data.descripcion)
    rol = rol_repository.create(db, rol)
    return RolResponse.model_validate(rol)


def update(db: Session, id_rol: int, data: RolUpdate) -> RolResponse:
    rol = rol_repository.get_by_id(db, id_rol)
    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Rol no encontrado"
        )
    update_data = data.model_dump(exclude_unset=True)
    rol = rol_repository.update(db, rol, update_data)
    return RolResponse.model_validate(rol)


def delete(db: Session, id_rol: int) -> None:
    rol = rol_repository.get_by_id(db, id_rol)
    if not rol:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Rol no encontrado"
        )
    rol_repository.delete(db, rol)
