from app.application.dto.request import LoginRequestDTO
from app.application.dto.response import TokenResponseDTO
from app.application.mappers.usuario_mapper import UsuarioApplicationMapper
from app.application.ports.auth_use_case import AuthUseCase
from app.common.security import create_access_token, verify_password
from app.domain.exceptions import UnauthorizedDomainException
from app.domain.ports.usuario_repository_port import UsuarioRepositoryPort


class AuthService(AuthUseCase):
    def __init__(self, usuario_repository: UsuarioRepositoryPort) -> None:
        self.usuario_repository = usuario_repository

    def login(self, request: LoginRequestDTO) -> TokenResponseDTO:
        usuario = self.usuario_repository.get_by_username(request.username)
        if not usuario or not verify_password(request.clave, usuario.clave):
            raise UnauthorizedDomainException("Credenciales invalidas.")

        token = create_access_token(
            {"sub": str(usuario.id), "username": usuario.username, "rol": usuario.rol.value}
        )
        return TokenResponseDTO(
            access_token=token,
            token_type="bearer",
            usuario=UsuarioApplicationMapper.to_response(usuario),
        )