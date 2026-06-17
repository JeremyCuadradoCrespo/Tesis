from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories import alerta_repository
from app.schemas.alerta import AlertaCreate, AlertaUpdate, AlertaResponse


def get_all(db: Session, skip: int = 0, limit: int = 100) -> list[AlertaResponse]:
    alertas = alerta_repository.get_all(db, skip=skip, limit=limit)
    return [AlertaResponse.model_validate(a) for a in alertas]


def get_by_id(db: Session, id_alerta: int) -> AlertaResponse:
    alerta = alerta_repository.get_by_id(db, id_alerta)
    if not alerta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Alerta no encontrada"
        )
    return AlertaResponse.model_validate(alerta)


def get_by_camara(db: Session, id_camara: int) -> list[AlertaResponse]:
    alertas = alerta_repository.get_by_camara(db, id_camara)
    return [AlertaResponse.model_validate(a) for a in alertas]


def create(db: Session, data: AlertaCreate) -> AlertaResponse:
    from app.models.alerta import Alerta

    alerta = Alerta(**data.model_dump())
    alerta = alerta_repository.create(db, alerta)
    return AlertaResponse.model_validate(alerta)


def update(db: Session, id_alerta: int, data: AlertaUpdate) -> AlertaResponse:
    alerta = alerta_repository.get_by_id(db, id_alerta)
    if not alerta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Alerta no encontrada"
        )
    update_data = data.model_dump(exclude_unset=True)
    alerta = alerta_repository.update(db, alerta, update_data)
    return AlertaResponse.model_validate(alerta)


def delete(db: Session, id_alerta: int) -> None:
    alerta = alerta_repository.get_by_id(db, id_alerta)
    if not alerta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Alerta no encontrada"
        )
    alerta_repository.delete(db, alerta)
