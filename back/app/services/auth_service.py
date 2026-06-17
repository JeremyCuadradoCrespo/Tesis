from sqlalchemy.orm import Session
from app.repositories.usuario_repository import get_by_correo, get_by_id
from app.repositories.permiso_repository import get_permisos_by_rol
from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
)


def login(db: Session, correo: str, contrasena: str) -> tuple | None:
    # 1. Buscar usuario por correo
    user = get_by_correo(db, correo)
    if not user:
        return None

    # 2. Verificar contraseña
    if not verify_password(contrasena, user.contrasena):
        return None

    # 3. Obtener permisos del rol
    permisos = get_permisos_by_rol(db, user.id_rol)

    # 4. Crear tokens con datos del usuario
    access_payload = {
        "sub": str(user.id_usuario),
        "rol": user.id_rol,
        "permisos": permisos,
    }
    access_token = create_access_token(access_payload)
    refresh_token = create_refresh_token({"sub": str(user.id_usuario)})

    # 5. Armar datos del usuario para la respuesta
    usuario_data = {
        "id_usuario": user.id_usuario,
        "nombre": user.nombre,
        "apelido": user.apelido,
        "correo": user.correo,
        "rol": user.rol_nombre,
        "permisos": permisos,
    }

    return access_token, refresh_token, usuario_data


def refresh_token(db: Session, refresh_token_str: str) -> str | None:
    # 1. Decodificar el refresh token
    payload = decode_token(refresh_token_str)
    if not payload or payload.get("type") != "refresh":
        return None

    # 2. Extraer id_usuario del payload
    user_id = int(payload["sub"])

    # 3. Verificar que el usuario aún existe
    user = get_by_id(db, user_id)
    if not user:
        return None

    # 4. Obtener permisos frescos
    permisos = get_permisos_by_rol(db, user.id_rol)

    # 5. Generar nuevo access_token
    access_payload = {
        "sub": str(user.id_usuario),
        "rol": user.id_rol,
        "permisos": permisos,
    }
    return create_access_token(access_payload)
