# API RESTful - Gestión de Países y Usuarios (Ejercicio N.° 26)

Backend desarrollado con **FastAPI** y **MySQL** bajo el patrón de **Arquitectura Hexagonal (Puertos y Adaptadores)** para la gestión de países y usuarios con autenticación basada en tokens **JWT** y control de acceso por roles (`ADMIN` y `USER`).

---

## Despliegue en Producción

* **URL Base de la API:** https://paises-backend-fastapi.onrender.com
* **Documentación Interactiva (Swagger UI):** https://paises-backend-fastapi.onrender.com/docs
* **Base de Datos en la Nube:** MySQL (Clever Cloud)

---

## Arquitectura Hexagonal

El proyecto separa la lógica de negocio de los detalles de infraestructura mediante las siguientes capas:

```text
app/
├── domain/          # Entidades puras (Pais, Usuario), excepciones y puertos (interfaces de repositorio)
├── application/     # Casos de uso y servicios de negocio (AuthService, UsuarioService, PaisService)
├── adapters/        # Adaptadores de salida hacia MySQL con SQLAlchemy (modelos ORM y repositorios)
├── entrypoints/     # Adaptadores de entrada REST v1 en FastAPI (controladores, esquemas Pydantic, JWT)
└── common/          # Configuración de entorno, cifrado con Bcrypt y generación/validación de JWT
```

---

## Tecnologías Utilizadas

* **Lenguaje:** Python 3
* **Framework Web:** FastAPI + Uvicorn
* **ORM y Base de Datos:** SQLAlchemy + PyMySQL + MySQL
* **Validación de Datos:** Pydantic v2
* **Seguridad:** JWT (`python-jose`) y Bcrypt (`passlib`)

---

## Ejecución en Entorno Local

1. **Clonar el repositorio e ingresar al proyecto:**
   ```bash
   git clone (https://github.com/hericco93/paises-backend-fastapi-ExamenFinal-DSW_WEB.git)
   cd paises-backend-fastapi-ExamenFinal-DSW_WEB
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno:**
   Crea un archivo `.env` en la raíz del proyecto basado en `.env.example`:
   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=tu_password
   DB_NAME=paises_db
   JWT_SECRET_KEY=clave_secreta_super_segura
   JWT_ALGORITHM=HS256
   JWT_EXPIRE_MINUTES=60
   ```

5. **Levantar el servidor local:**
   ```bash
   uvicorn app.main:app --reload
   ```
   Documentación local disponible en: `http://127.0.0.1:8000/docs`

---

## Endpoints Principales (`/api/v1`)

### Autenticación
* `POST /api/v1/auth/register` — Registro de usuarios (`ADMIN` o `USER`).
* `POST /api/v1/auth/login` — Inicio de sesión y obtención de `access_token` JWT.

### Países (Requiere autenticación Bearer JWT)
* `GET /api/v1/paises` — Listar todos los países (`ADMIN` y `USER`).
* `GET /api/v1/paises/{pais_id}` — Consultar un país por ID (`ADMIN` y `USER`).
* `POST /api/v1/paises` — Crear un nuevo país (`Solo ADMIN`).
* `PUT /api/v1/paises/{pais_id}` — Actualizar un país existente (`Solo ADMIN`).
* `DELETE /api/v1/paises/{pais_id}` — Eliminar un país (`Solo ADMIN`).

### Usuarios (Requiere rol `ADMIN`)
* `GET /api/v1/usuarios` — Listar usuarios registrados.
* `GET /api/v1/usuarios/{usuario_id}` — Consultar usuario por ID.
* `PUT /api/v1/usuarios/{usuario_id}` — Actualizar datos o rol de usuario.
* `DELETE /api/v1/usuarios/{usuario_id}` — Eliminar usuario.

---

## Autor

* **Estudiante:** [Tu Nombre Completo]
* **Asignatura:** Desarrollo de Software Web - Examen Final