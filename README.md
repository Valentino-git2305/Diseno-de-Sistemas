# Diseño de Sistemas

**Valentino Molinelli**

Repositorio de la materia: trabajos prácticos y ejercicios de la cursada.

Por ahora contiene el desarrollo de APIs REST con **FastAPI**, en `fastapi-backend/`.

## Estructura

```
fastapi-backend/
├── .venv/                    Entorno virtual
├── requirements.txt          fastapi[standard]
├── u_01/                     Ejercicios Unidad 1
│   ├── u1_ej1/               Primer endpoint
│   ├── u1_ej2/               Parámetros de ruta (Path Params)
│   ├── u1_ej3/               Path Params con Enum
│   ├── u1_ej4/               Parámetros de consulta (Query Params)
│   ├── u1_ej5/               Request Body (POST + JSON + Pydantic)
│   ├── u1_ej6/               Validaciones (Annotated + Query/Path)
│   └── u1_ej7/               Response Model, estados HTTP y errores
├── u1_ej_8_integrador/       Ejercicio integrador
│   ├── app/
│   │   ├── main.py           Punto de entrada: create_app() + include_router
│   │   └── modules/
│   │       ├── categoria/    routers.py · schemas.py · services.py
│   │       └── producto/     routers.py · schemas.py · services.py
│   └── tests/
│       └── test_api.http
└── u_02/                     Ejercicios Unidad 2
```

## Puesta en marcha

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Cómo correr los ejercicios

Cada ejercicio se levanta desde su propia carpeta:

```bash
cd u_01/u1_ej1
python -m fastapi dev main.py
```

El integrador se levanta desde su raíz, porque los imports son `app.modules...`:

```bash
cd u1_ej_8_integrador
python -m fastapi dev app/main.py
```

En ambos casos la API queda en http://127.0.0.1:8000 y la documentación
interactiva en http://127.0.0.1:8000/docs

## Pruebas

Los archivos `.http` de cada carpeta se ejecutan con la extensión
**REST Client** de VS Code: se abre el archivo y se hace clic en
*Send Request* sobre cada bloque.

## Ejercicio integrador

API de stock para una bicicletería, organizada en módulos. Aplica separación
de responsabilidades:

| Capa | Responsabilidad |
|---|---|
| `routers.py` | Solo HTTP: rutas, status codes, manejo de errores |
| `schemas.py` | Validación y contratos de datos (Pydantic) |
| `services.py` | Lógica de negocio, sin conocer nada de HTTP |

El flujo de una petición es:

```
main.py → include_router → router → service → respuesta JSON (response_model)
```

Los datos se guardan en listas en memoria, así que se reinician al levantar
el servidor de nuevo.
