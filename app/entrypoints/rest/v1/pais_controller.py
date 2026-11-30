from fastapi import APIRouter, Depends, Response, status

from app.application.dto.queries import ObtenerPaisPorIdQuery
from app.application.services.pais_service import PaisService
from app.domain.constants import RolUsuario
from app.entrypoints.rest.v1.dependencies import get_pais_service, require_roles
from app.entrypoints.rest.v1.mappers import RestV1Mapper
from app.entrypoints.rest.v1.schemas import (
    PaisCreateSchema,
    PaisResponseSchema,
    PaisUpdateSchema,
)

router = APIRouter(prefix="/api/v1/paises", tags=["Paises"])


@router.post(
    "",
    response_model=PaisResponseSchema,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def crear_pais(
    payload: PaisCreateSchema,
    service: PaisService = Depends(get_pais_service),
) -> PaisResponseSchema:
    result = service.crear_pais(RestV1Mapper.to_crear_pais_cmd(payload))
    return RestV1Mapper.to_pais_response(result)


@router.get(
    "",
    response_model=list[PaisResponseSchema],
    dependencies=[Depends(require_roles(RolUsuario.ADMIN, RolUsuario.USER))],
)
def listar_paises(
    service: PaisService = Depends(get_pais_service),
) -> list[PaisResponseSchema]:
    return [RestV1Mapper.to_pais_response(p) for p in service.listar_paises()]


@router.get(
    "/{pais_id}",
    response_model=PaisResponseSchema,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN, RolUsuario.USER))],
)
def obtener_pais(
    pais_id: int,
    service: PaisService = Depends(get_pais_service),
) -> PaisResponseSchema:
    result = service.obtener_pais(ObtenerPaisPorIdQuery(pais_id=pais_id))
    return RestV1Mapper.to_pais_response(result)


@router.put(
    "/{pais_id}",
    response_model=PaisResponseSchema,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def actualizar_pais(
    pais_id: int,
    payload: PaisUpdateSchema,
    service: PaisService = Depends(get_pais_service),
) -> PaisResponseSchema:
    result = service.actualizar_pais(
        RestV1Mapper.to_actualizar_pais_cmd(pais_id, payload)
    )
    return RestV1Mapper.to_pais_response(result)


@router.delete(
    "/{pais_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_roles(RolUsuario.ADMIN))],
)
def eliminar_pais(
    pais_id: int,
    service: PaisService = Depends(get_pais_service),
) -> Response:
    service.eliminar_pais(pais_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)