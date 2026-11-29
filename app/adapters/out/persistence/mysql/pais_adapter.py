from sqlalchemy.orm import Session

from app.adapters.out.persistence.mysql.mappers import PaisPersistenceMapper
from app.adapters.out.persistence.mysql.models import PaisORM
from app.domain.models.pais import Pais
from app.domain.ports.pais_repository_port import PaisRepositoryPort


class PaisMySQLAdapter(PaisRepositoryPort):
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, pais: Pais) -> Pais:
        orm = PaisPersistenceMapper.to_orm(pais)
        self.db.add(orm)
        self.db.commit()
        self.db.refresh(orm)
        return PaisPersistenceMapper.to_domain(orm)

    def get_by_id(self, pais_id: int) -> Pais | None:
        orm = self.db.query(PaisORM).filter(PaisORM.id == pais_id).first()
        return PaisPersistenceMapper.to_domain(orm) if orm else None

    def get_by_nombre(self, nombre: str) -> Pais | None:
        orm = self.db.query(PaisORM).filter(PaisORM.nombre == nombre).first()
        return PaisPersistenceMapper.to_domain(orm) if orm else None

    def list_all(self) -> list[Pais]:
        registros = self.db.query(PaisORM).all()
        return [PaisPersistenceMapper.to_domain(r) for r in registros]

    def update(self, pais: Pais) -> Pais:
        orm = self.db.query(PaisORM).filter(PaisORM.id == pais.id).first()
        orm.nombre = pais.nombre
        orm.presidente = pais.presidente
        orm.continente = pais.continente
        orm.nombre_himno = pais.nombre_himno
        orm.num_habitantes = pais.num_habitantes
        orm.num_departamentos = pais.num_departamentos
        orm.num_municipios = pais.num_municipios
        orm.idioma_principal = pais.idioma_principal
        orm.num_universidades = pais.num_universidades
        orm.tipo_democracia = pais.tipo_democracia
        self.db.commit()
        self.db.refresh(orm)
        return PaisPersistenceMapper.to_domain(orm)

    def delete(self, pais_id: int) -> None:
        orm = self.db.query(PaisORM).filter(PaisORM.id == pais_id).first()
        if orm:
            self.db.delete(orm)
            self.db.commit()