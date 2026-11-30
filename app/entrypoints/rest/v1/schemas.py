from collections.abc import Callable

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.adapters.out.persistence.mysql.config import get_db
from app.adapters.out.persistence.mysql.pais_adapter import PaisMySQLAdapter
from app.adapters.out.persistence.mysql.usuario_adapter import UsuarioMySQLAdapter
from app.application.services.auth_service import AuthService
from app.application.services.pais_service import PaisService
from app.application.services.usuario_service import UsuarioService
from app.common.security import decode_access_token
from app.domain.constants import RolUsuario
from app.domain.exceptions import (
    ForbiddenDomainException,
    UnauthorizedDomainException,
)

bearer_scheme = HTTPBearer(auto_error=False)


def get_auth_service(db: Session = Depends(get_db)) -> AuthService:
    return AuthService(UsuarioMySQLAdapter(db))


def get_usuario_service(db: Session = Depends(get_db)) -> UsuarioService:
    return UsuarioService(UsuarioMySQLAdapter(db))


def get_pais_service(db: Session = Depends(get_db)) -> PaisService:
    return PaisService(PaisMySQLAdapter(db))


def get_current_user_payload(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict:
    if not credentials:
        raise UnauthorizedDomainException("Token de autenticacion requerido.")
    try:
        return decode_access_token(credentials.credentials)
    except ValueError as exc:
        raise UnauthorizedDomainException(str(exc)) from exc


def require_roles(*roles_permitidos: RolUsuario) -> Callable:
    def _checker(payload: dict = Depends(get_current_user_payload)) -> dict:
        rol_usuario = payload.get("rol")
        permitidos = {r.value for r in roles_permitidos}
        if rol_usuario not in permitidos:
            raise ForbiddenDomainException(
                "No tienes permisos suficientes para realizar esta accion."
            )
        return payload

    return _checker