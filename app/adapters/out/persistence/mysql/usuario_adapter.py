from sqlalchemy.orm import Session

from app.adapters.out.persistence.mysql.mappers import UsuarioPersistenceMapper
from app.adapters.out.persistence.mysql.models import UsuarioORM
from app.domain.models.usuario import Usuario
from app.domain.ports.usuario_repository_port import UsuarioRepositoryPort


class UsuarioMySQLAdapter(UsuarioRepositoryPort):
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(self, usuario: Usuario) -> Usuario:
        orm = UsuarioPersistenceMapper.to_orm(usuario)
        self.db.add(orm)
        self.db.commit()
        self.db.refresh(orm)
        return UsuarioPersistenceMapper.to_domain(orm)

    def get_by_id(self, usuario_id: int) -> Usuario | None:
        orm = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario_id).first()
        return UsuarioPersistenceMapper.to_domain(orm) if orm else None

    def get_by_username(self, username: str) -> Usuario | None:
        orm = self.db.query(UsuarioORM).filter(UsuarioORM.username == username).first()
        return UsuarioPersistenceMapper.to_domain(orm) if orm else None

    def list_all(self) -> list[Usuario]:
        registros = self.db.query(UsuarioORM).all()
        return [UsuarioPersistenceMapper.to_domain(r) for r in registros]

    def update(self, usuario: Usuario) -> Usuario:
        orm = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario.id).first()
        orm.nombre = usuario.nombre
        orm.clave = usuario.clave
        orm.rol = usuario.rol.value
        self.db.commit()
        self.db.refresh(orm)
        return UsuarioPersistenceMapper.to_domain(orm)

    def delete(self, usuario_id: int) -> None:
        orm = self.db.query(UsuarioORM).filter(UsuarioORM.id == usuario_id).first()
        if orm:
            self.db.delete(orm)
            self.db.commit()