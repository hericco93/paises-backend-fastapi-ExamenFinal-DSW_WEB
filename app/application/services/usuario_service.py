from app.application.dto.command import ActualizarUsuarioCommand, CrearUsuarioCommand
from app.application.dto.queries import ObtenerUsuarioPorIdQuery
from app.application.dto.response import UsuarioResponseDTO
from app.application.mappers.usuario_mapper import UsuarioApplicationMapper
from app.application.ports.usuario_use_case import UsuarioUseCase
from app.common.security import hash_password
from app.domain.exceptions import ConflictDomainException, NotFoundDomainException
from app.domain.models.usuario import Usuario
from app.domain.ports.usuario_repository_port import UsuarioRepositoryPort


class UsuarioService(UsuarioUseCase):
    def __init__(self, usuario_repository: UsuarioRepositoryPort) -> None:
        self.usuario_repository = usuario_repository

    def crear_usuario(self, command: CrearUsuarioCommand) -> UsuarioResponseDTO:
        existente = self.usuario_repository.get_by_username(command.username)
        if existente:
            raise ConflictDomainException(
                f"Ya existe un usuario con el username '{command.username}'."
            )

        nuevo_usuario = Usuario(
            id=None,
            username=command.username,
            nombre=command.nombre,
            clave=hash_password(command.clave),
            rol=command.rol,
        )
        creado = self.usuario_repository.create(nuevo_usuario)
        return UsuarioApplicationMapper.to_response(creado)

    def obtener_usuario(self, query: ObtenerUsuarioPorIdQuery) -> UsuarioResponseDTO:
        usuario = self.usuario_repository.get_by_id(query.usuario_id)
        if not usuario:
            raise NotFoundDomainException(
                f"Usuario con id {query.usuario_id} no encontrado."
            )
        return UsuarioApplicationMapper.to_response(usuario)

    def listar_usuarios(self) -> list[UsuarioResponseDTO]:
        usuarios = self.usuario_repository.list_all()
        return [UsuarioApplicationMapper.to_response(u) for u in usuarios]

    def actualizar_usuario(self, command: ActualizarUsuarioCommand) -> UsuarioResponseDTO:
        actual = self.usuario_repository.get_by_id(command.usuario_id)
        if not actual:
            raise NotFoundDomainException(
                f"Usuario con id {command.usuario_id} no encontrado."
            )

        actualizado = Usuario(
            id=actual.id,
            username=actual.username,
            nombre=command.nombre if command.nombre is not None else actual.nombre,
            clave=hash_password(command.clave) if command.clave else actual.clave,
            rol=command.rol if command.rol is not None else actual.rol,
        )
        guardado = self.usuario_repository.update(actualizado)
        return UsuarioApplicationMapper.to_response(guardado)

    def eliminar_usuario(self, usuario_id: int) -> None:
        actual = self.usuario_repository.get_by_id(usuario_id)
        if not actual:
            raise NotFoundDomainException(f"Usuario con id {usuario_id} no encontrado.")
        self.usuario_repository.delete(usuario_id)