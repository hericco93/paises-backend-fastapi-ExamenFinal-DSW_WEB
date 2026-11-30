from fastapi import APIRouter, Depends, Response, status

from app.application.dto.queries import ObtenerUsuarioPorIdQuery
from app.application.services.usuario_service import UsuarioService
from app.domain.constants import RolUsuario
from app.entrypoints.rest.v1.dependencies import get_usuario_service, require_roles
from app.entrypoints.rest.v1.mappers import RestV1Mapper
from app.entrypoints.rest.v1.schemas import (
    UsuarioCreateSchema,
    UsuarioResponseSchema,
    UsuarioUpdateSchema,
)

router = APIRouter(prefix="/api/v1/usuarios", tags=["Usuarios"])


@router.post(
    "",
    response_model=UsuarioResponseSchema,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def crear_usuario(
    payload: UsuarioCreateSchema,
    service: UsuarioService = Depends(get_usuario_service),
) -> UsuarioResponseSchema:
    result = service.crear_usuario(RestV1Mapper.to_crear_usuario_cmd(payload))
    return RestV1Mapper.to_usuario_response(result)


@router.get(
    "",
    response_model=list[UsuarioResponseSchema],
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def listar_usuarios(
    service: UsuarioService = Depends(get_usuario_service),
) -> list[UsuarioResponseSchema]:
    return [RestV1Mapper.to_usuario_response(u) for u in service.listar_usuarios()]


@router.get(
    "/{usuario_id}",
    response_model=UsuarioResponseSchema,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN, RolUsuario.USER))],
)
def obtener_usuario(
    usuario_id: int,
    service: UsuarioService = Depends(get_usuario_service),
) -> UsuarioResponseSchema:
    result = service.obtener_usuario(ObtenerUsuarioPorIdQuery(usuario_id=usuario_id))
    return RestV1Mapper.to_usuario_response(result)


@router.put(
    "/{usuario_id}",
    response_model=UsuarioResponseSchema,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def actualizar_usuario(
    usuario_id: int,
    payload: UsuarioUpdateSchema,
    service: UsuarioService = Depends(get_usuario_service),
) -> UsuarioResponseSchema:
    result = service.actualizar_usuario(
        RestV1Mapper.to_actualizar_usuario_cmd(usuario_id, payload)
    )
    return RestV1Mapper.to_usuario_response(result)


@router.delete(
    "/{usuario_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def eliminar_usuario(
    usuario_id: int,
    service: UsuarioService = Depends(get_usuario_service),
) -> Response:
    service.eliminar_usuario(usuario_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)