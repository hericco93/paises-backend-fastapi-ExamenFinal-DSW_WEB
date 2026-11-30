from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.domain.exceptions import (
    ConflictDomainException,
    ForbiddenDomainException,
    NotFoundDomainException,
    UnauthorizedDomainException,
    ValidationDomainException,
)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(ValidationDomainException)
    async def validation_handler(
        _request: Request, exc: ValidationDomainException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": str(exc)},
        )

    @app.exception_handler(UnauthorizedDomainException)
    async def unauthorized_handler(
        _request: Request, exc: UnauthorizedDomainException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": str(exc)},
        )

    @app.exception_handler(ForbiddenDomainException)
    async def forbidden_handler(
        _request: Request, exc: ForbiddenDomainException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={"detail": str(exc)},
        )

    @app.exception_handler(NotFoundDomainException)
    async def not_found_handler(
        _request: Request, exc: NotFoundDomainException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": str(exc)},
        )

    @app.exception_handler(ConflictDomainException)
    async def conflict_handler(
        _request: Request, exc: ConflictDomainException
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": str(exc)},
        )