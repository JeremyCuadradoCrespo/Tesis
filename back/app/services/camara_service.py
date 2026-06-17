from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories import camara_repository
from app.schemas.camara import CamaraCreate, CamaraUpdate, CamaraResponse


def get_all(db: Session, skip: int = 0, limit: int = 100) -> list[CamaraResponse]:
    camaras = camara_repository.get_all(db, skip=skip, limit=limit)
    return [CamaraResponse.model_validate(c) for c in camaras]


def get_by_id(db: Session, id_camara: int) -> CamaraResponse:
    camara = camara_repository.get_by_id(db, id_camara)
    if not camara:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cámara no encontrada"
        )
    return CamaraResponse.model_validate(camara)


def get_by_zona(db: Session, id_zona: int) -> list[CamaraResponse]:
    camaras = camara_repository.get_by_zona(db, id_zona)
    return [CamaraResponse.model_validate(c) for c in camaras]


def create(db: Session, data: CamaraCreate) -> CamaraResponse:
    from app.models.camara import Camara
    from datetime import datetime

    camara = Camara(**data.model_dump(), ultima_conexion=datetime.utcnow())
    camara = camara_repository.create(db, camara)
    return CamaraResponse.model_validate(camara)


def update(db: Session, id_camara: int, data: CamaraUpdate) -> CamaraResponse:
    camara = camara_repository.get_by_id(db, id_camara)
    if not camara:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cámara no encontrada"
        )
    update_data = data.model_dump(exclude_unset=True)
    camara = camara_repository.update(db, camara, update_data)
    return CamaraResponse.model_validate(camara)


def delete(db: Session, id_camara: int) -> None:
    camara = camara_repository.get_by_id(db, id_camara)
    if not camara:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Cámara no encontrada"
        )
    camara_repository.delete(db, camara)
