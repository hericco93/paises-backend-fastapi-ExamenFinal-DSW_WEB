from fastapi import APIRouter, Depends, status

from app.application.services.auth_service import AuthService
from app.application.services.usuario_service import UsuarioService
from app.entrypoints.rest.v1.dependencies import get_auth_service, get_usuario_service
from app.entrypoints.rest.v1.mappers import RestV1Mapper
from app.entrypoints.rest.v1.schemas import (
    LoginRequestSchema,
    TokenResponseSchema,
    UsuarioCreateSchema,
    UsuarioResponseSchema,
)

router = APIRouter(prefix="/api/v1/auth", tags=["Autenticacion"])


@router.post("/login", response_model=TokenResponseSchema, status_code=status.HTTP_200_OK)
def login(
    payload: LoginRequestSchema,
    auth_service: AuthService = Depends(get_auth_service),
) -> TokenResponseSchema:
    result = auth_service.login(RestV1Mapper.to_login_dto(payload))
    return RestV1Mapper.to_token_response(result)


@router.post(
    "/register",
    response_model=UsuarioResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
def register(
    payload: UsuarioCreateSchema,
    usuario_service: UsuarioService = Depends(get_usuario_service),
) -> UsuarioResponseSchema:
    result = usuario_service.crear_usuario(RestV1Mapper.to_crear_usuario_cmd(payload))
    return RestV1Mapper.to_usuario_response(result)