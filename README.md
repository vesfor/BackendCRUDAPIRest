# BackendCRUDAPIRest

CRUD REST API construida con **FastAPI**, organizada por capas (routers, services, repositories, models, schemas).

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
uvicorn app.main:app --reload
```

Docs interactivas: http://127.0.0.1:8000/docs

## Estructura

```
app
   main.py                # arranque de la app, incluye routers
   database.py            # engine, sesión, Base, get_db
   models/producto.py     # modelo ORM (SQLAlchemy)
   schemas/producto.py    # DTOs de entrada/salida (Pydantic)
   repositories/          # acceso a datos, sin lógica de negocio
   services/               # lógica de negocio, sin SQL ni HTTP
    routers/producto.py    # endpoints HTTP, sin lógica de negocio
```
