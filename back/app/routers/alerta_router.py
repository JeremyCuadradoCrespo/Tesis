from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from app.core.dependencies import get_db, get_current_user
from app.models.usuario import Usuario
from app.schemas.alerta import AlertaCreate, AlertaUpdate, AlertaResponse
from app.services import alerta_service

router = APIRouter(prefix="/alertas", tags=["Alertas"])


@router.get("/", response_model=list[AlertaResponse])
def list_alertas(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_user),
):
    return alerta_service.get_all(db, skip=skip, limit=limit)


@router.get("/{id_alerta}", response_model=AlertaResponse)
def get_alerta(
    id_alerta: int,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_user),
):
    return alerta_service.get_by_id(db, id_alerta)


@router.post("/", response_model=AlertaResponse, status_code=status.HTTP_201_CREATED)
def create_alerta(
    data: AlertaCreate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_user),
):
    return alerta_service.create(db, data)


@router.put("/{id_alerta}", response_model=AlertaResponse)
def update_alerta(
    id_alerta: int,
    data: AlertaUpdate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_user),
):
    return alerta_service.update(db, id_alerta, data)


@router.delete("/{id_alerta}", status_code=status.HTTP_204_NO_CONTENT)
def delete_alerta(
    id_alerta: int,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_current_user),
):
    alerta_service.delete(db, id_alerta)
