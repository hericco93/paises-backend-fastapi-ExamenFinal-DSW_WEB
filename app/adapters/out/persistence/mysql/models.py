from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.adapters.out.persistence.mysql.config import Base


class UsuarioORM(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False, index=True)
    nombre: Mapped[str] = mapped_column(String(120), nullable=False)
    clave: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[str] = mapped_column(String(20), nullable=False, default="USER")


class PaisORM(Base):
    __tablename__ = "paises"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    presidente: Mapped[str] = mapped_column(String(120), nullable=False)
    continente: Mapped[str] = mapped_column(String(50), nullable=False)
    nombre_himno: Mapped[str] = mapped_column(String(150), nullable=False)
    num_habitantes: Mapped[int] = mapped_column(Integer, nullable=False)
    num_departamentos: Mapped[int] = mapped_column(Integer, nullable=False)
    num_municipios: Mapped[int] = mapped_column(Integer, nullable=False)
    idioma_principal: Mapped[str] = mapped_column(String(80), nullable=False)
    num_universidades: Mapped[int] = mapped_column(Integer, nullable=False)
    tipo_democracia: Mapped[str] = mapped_column(String(100), nullable=False)