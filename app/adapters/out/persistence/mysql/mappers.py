from app.adapters.out.persistence.mysql.models import PaisORM, UsuarioORM
from app.domain.constants import RolUsuario
from app.domain.models.pais import Pais
from app.domain.models.usuario import Usuario


class UsuarioPersistenceMapper:
    @staticmethod
    def to_domain(orm: UsuarioORM) -> Usuario:
        return Usuario(
            id=orm.id,
            username=orm.username,
            nombre=orm.nombre,
            clave=orm.clave,
            rol=RolUsuario(orm.rol),
        )

    @staticmethod
    def to_orm(domain: Usuario) -> UsuarioORM:
        return UsuarioORM(
            id=domain.id,
            username=domain.username,
            nombre=domain.nombre,
            clave=domain.clave,
            rol=domain.rol.value,
        )


class PaisPersistenceMapper:
    @staticmethod
    def to_domain(orm: PaisORM) -> Pais:
        return Pais(
            id=orm.id,
            nombre=orm.nombre,
            presidente=orm.presidente,
            continente=orm.continente,
            nombre_himno=orm.nombre_himno,
            num_habitantes=orm.num_habitantes,
            num_departamentos=orm.num_departamentos,
            num_municipios=orm.num_municipios,
            idioma_principal=orm.idioma_principal,
            num_universidades=orm.num_universidades,
            tipo_democracia=orm.tipo_democracia,
        )

    @staticmethod
    def to_orm(domain: Pais) -> PaisORM:
        return PaisORM(
            id=domain.id,
            nombre=domain.nombre,
            presidente=domain.presidente,
            continente=domain.continente,
            nombre_himno=domain.nombre_himno,
            num_habitantes=domain.num_habitantes,
            num_departamentos=domain.num_departamentos,
            num_municipios=domain.num_municipios,
            idioma_principal=domain.idioma_principal,
            num_universidades=domain.num_universidades,
            tipo_democracia=domain.tipo_democracia,
        )