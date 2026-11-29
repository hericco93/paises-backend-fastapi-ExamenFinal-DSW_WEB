from app.application.dto.response import UsuarioResponseDTO
from app.domain.models.usuario import Usuario


class UsuarioApplicationMapper:
    @staticmethod
    def to_response(usuario: Usuario) -> UsuarioResponseDTO:
        return UsuarioResponseDTO(
            id=usuario.id,
            username=usuario.username,
            nombre=usuario.nombre,
            rol=usuario.rol.value,
        )