class DomainException(Exception):
    """Excepcion base del dominio."""


class ValidationDomainException(DomainException):
    """Error de validacion de reglas del negocio."""


class NotFoundDomainException(DomainException):
    """Recurso no encontrado en el dominio."""


class ConflictDomainException(DomainException):
    """Conflicto por duplicidad de registros."""


class UnauthorizedDomainException(DomainException):
    """Credenciales invalidas o usuario no autenticado."""


class ForbiddenDomainException(DomainException):
    """Usuario autenticado sin permisos suficientes."""