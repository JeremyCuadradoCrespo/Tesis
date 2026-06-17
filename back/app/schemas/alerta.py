from pydantic import BaseModel
from pydantic.config import ConfigDict
from datetime import datetime


class AlertaBase(BaseModel):
    id_camara: int
    fecha_hora_deteccion: datetime | None = None
    segundos_transcurridos: int | None = None
    estado_alerta: str | None = None


class AlertaCreate(AlertaBase):
    pass


class AlertaUpdate(BaseModel):
    estado_alerta: str | None = None
    segundos_transcurridos: int | None = None


class AlertaResponse(AlertaBase):
    id_alerta: int

    model_config = ConfigDict(from_attributes=True)
