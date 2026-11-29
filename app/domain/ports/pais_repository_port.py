from abc import ABC, abstractmethod

from app.domain.models.pais import Pais


class PaisRepositoryPort(ABC):
    @abstractmethod
    def create(self, pais: Pais) -> Pais:
        pass

    @abstractmethod
    def get_by_id(self, pais_id: int) -> Pais | None:
        pass

    @abstractmethod
    def get_by_nombre(self, nombre: str) -> Pais | None:
        pass

    @abstractmethod
    def list_all(self) -> list[Pais]:
        pass

    @abstractmethod
    def update(self, pais: Pais) -> Pais:
        pass

    @abstractmethod
    def delete(self, pais_id: int) -> None:
        pass