# API REST de Países y Usuarios — Arquitectura Hexagonal

API REST desarrollada con **FastAPI**, **SQLAlchemy**, **MySQL** y autenticación **JWT** basada en roles (`ADMIN` y `USER`), estructurada bajo **Arquitectura Hexagonal (Puertos y Adaptadores)**.

## Arquitectura del Proyecto

```text
app/
├── common/                 # Configuración global y utilidades de seguridad (JWT, bcrypt)
├── domain/                 # Modelos de dominio, constantes, excepciones y puertos de salida
├── application/            # DTOs (command, queries, request, response), mappers, puertos de entrada y servicios
├── adapters/
│   └── out/persistence/    # Adaptadores MySQL (SQLAlchemy ORM, mappers y repositorios)
├── entrypoints/
│   └── rest/v1/            # Controladores REST, schemas Pydantic, mappers y dependencias JWT
└── main.py                 # Punto de entrada FastAPI, CORS y manejo global de excepciones