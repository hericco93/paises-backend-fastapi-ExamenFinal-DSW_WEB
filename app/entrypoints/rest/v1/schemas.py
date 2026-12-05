from pydantic import BaseModel, Field


class LoginRequestSchema(BaseModel):
    username: str = Field(..., min_length=3, max_length=80)
    clave: str = Field(..., min_length=4, max_length=120)


class UsuarioCreateSchema(BaseModel):
    username: str = Field(..., min_length=3, max_length=80)
    nombre: str = Field(..., min_length=2, max_length=120)
    clave: str = Field(..., min_length=4, max_length=120)
    rol: str = Field(default="USER", description="ADMIN o USER")


class UsuarioUpdateSchema(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=120)
    clave: str | None = Field(default=None, min_length=4, max_length=120)
    rol: str | None = Field(default=None, description="ADMIN o USER")


class UsuarioResponseSchema(BaseModel):
    id: int
    username: str
    nombre: str
    rol: str


class TokenResponseSchema(BaseModel):
    access_token: str
    token_type: str
    usuario: UsuarioResponseSchema


class PaisCreateSchema(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    presidente: str = Field(..., min_length=2, max_length=120)
    continente: str = Field(..., min_length=3, max_length=50)
    nombre_himno: str = Field(..., min_length=2, max_length=150)
    num_habitantes: int = Field(..., ge=0)
    num_departamentos: int = Field(..., ge=0)
    num_municipios: int = Field(..., ge=0)
    idioma_principal: str = Field(..., min_length=2, max_length=80)
    num_universidades: int = Field(..., ge=0)
    tipo_democracia: str = Field(..., min_length=2, max_length=100)


class PaisUpdateSchema(PaisCreateSchema):
    pass


class PaisResponseSchema(BaseModel):
    id: int
    nombre: str
    presidente: str
    continente: str
    nombre_himno: str
    num_habitantes: int
    num_departamentos: int
    num_municipios: int
    idioma_principal: str
    num_universidades: int
    tipo_democracia: str