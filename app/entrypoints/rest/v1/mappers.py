from app.application.dto.command import (
    ActualizarPaisCommand,
    ActualizarUsuarioCommand,
    CrearPaisCommand,
    CrearUsuarioCommand,
)
from app.application.dto.request import LoginRequestDTO
from app.application.dto.response import (
    PaisResponseDTO,
    TokenResponseDTO,
    UsuarioResponseDTO,
)
from app.entrypoints.rest.v1.schemas import (
    LoginRequestSchema,
    PaisCreateSchema,
    PaisResponseSchema,
    PaisUpdateSchema,
    TokenResponseSchema,
    UsuarioCreateSchema,
    UsuarioResponseSchema,
    UsuarioUpdateSchema,
)


class RestV1Mapper:
    @staticmethod
    def to_login_dto(schema: LoginRequestSchema) -> LoginRequestDTO:
        return LoginRequestDTO(username=schema.username, clave=schema.clave)

    @staticmethod
    def to_crear_usuario_cmd(schema: UsuarioCreateSchema) -> CrearUsuarioCommand:
        return CrearUsuarioCommand(
            username=schema.username,
            nombre=schema.nombre,
            clave=schema.clave,
            rol=schema.rol,
        )

    @staticmethod
    def to_actualizar_usuario_cmd(
        usuario_id: int, schema: UsuarioUpdateSchema
    ) -> ActualizarUsuarioCommand:
        return ActualizarUsuarioCommand(
            usuario_id=usuario_id,
            nombre=schema.nombre,
            clave=schema.clave,
            rol=schema.rol,
        )

    @staticmethod
    def to_usuario_response(dto: UsuarioResponseDTO) -> UsuarioResponseSchema:
        return UsuarioResponseSchema(
            id=dto.id,
            username=dto.username,
            nombre=dto.nombre,
            rol=dto.rol,
        )

    @staticmethod
    def to_token_response(dto: TokenResponseDTO) -> TokenResponseSchema:
        return TokenResponseSchema(
            access_token=dto.access_token,
            token_type=dto.token_type,
            usuario=RestV1Mapper.to_usuario_response(dto.usuario),
        )

    @staticmethod
    def to_crear_pais_cmd(schema: PaisCreateSchema) -> CrearPaisCommand:
        return CrearPaisCommand(**schema.model_dump())

    @staticmethod
    def to_actualizar_pais_cmd(
        pais_id: int, schema: PaisUpdateSchema
    ) -> ActualizarPaisCommand:
        return ActualizarPaisCommand(pais_id=pais_id, **schema.model_dump())

    @staticmethod
    def to_pais_response(dto: PaisResponseDTO) -> PaisResponseSchema:
        return PaisResponseSchema(**dto.__dict__)