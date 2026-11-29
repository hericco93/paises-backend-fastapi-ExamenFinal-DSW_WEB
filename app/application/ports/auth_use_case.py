from abc import ABC, abstractmethod

from app.application.dto.request import LoginRequestDTO
from app.application.dto.response import TokenResponseDTO


class AuthUseCase(ABC):
    @abstractmethod
    def login(self, request: LoginRequestDTO) -> TokenResponseDTO:
        pass