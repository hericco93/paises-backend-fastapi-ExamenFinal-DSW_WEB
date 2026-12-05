import time
import logging

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.adapters.out.persistence.mysql.config import Base, engine
from app.adapters.out.persistence.mysql import models  # noqa: F401
from app.common.config import settings
from app.entrypoints.rest.exception_handlers import register_exception_handlers
from app.entrypoints.rest.v1.auth_controller import router as auth_router
from app.entrypoints.rest.v1.pais_controller import router as pais_router
from app.entrypoints.rest.v1.usuario_controller import router as usuario_router


logger = logging.getLogger("uvicorn")

@asynccontextmanager
async def lifespan(app: FastAPI):
    for intento in range(3):
        try:
            Base.metadata.create_all(bind=engine)
            logger.info("Conexión exitosa con MySQL en Clever Cloud.")
            break
        except Exception as e:
            logger.warning(f"Intento {intento + 1}/3: MySQL no respondió al iniciar ({e})")
            time.sleep(2)
    yield

@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API REST con Arquitectura Hexagonal, FastAPI, MySQL y JWT.",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)

app.include_router(auth_router)
app.include_router(usuario_router)
app.include_router(pais_router)


@app.get("/", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": settings.APP_NAME}