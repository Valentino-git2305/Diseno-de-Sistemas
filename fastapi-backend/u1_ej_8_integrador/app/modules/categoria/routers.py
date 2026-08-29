from typing import List

from fastapi import APIRouter, HTTPException, Path, Query, status

from . import schemas, services

router = APIRouter(prefix="/categorias", tags=["Categorías"])


# ---------------------------------------------------------
# ALTA DE CATEGORÍA
# Método: POST | Endpoint: /categorias | Estado: 201 Created
# ---------------------------------------------------------
@router.post(
    "/", response_model=schemas.CategoriaRead, status_code=status.HTTP_201_CREATED
)
def alta_categoria(categoria: schemas.CategoriaCreate):
    return services.crear(categoria)


# ---------------------------------------------------------
# LISTAR CATEGORÍAS
# Método: GET | Endpoint: /categorias | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/", response_model=List[schemas.CategoriaRead], status_code=status.HTTP_200_OK
)
def listar_categorias(skip: int = Query(0, ge=0), limit: int = Query(10, le=50)):
    return services.obtener_todas(skip, limit)


# ---------------------------------------------------------
# DETALLE DE CATEGORÍA
# Método: GET | Endpoint: /categorias/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK
)
def detalle_categoria(id: int = Path(..., gt=0)):
    categoria = services.obtener_por_id(id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return categoria


# ---------------------------------------------------------
# ACTUALIZACIÓN (Reemplazo Total)
# Método: PUT | Endpoint: /categorias/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}", response_model=schemas.CategoriaRead, status_code=status.HTTP_200_OK
)
def actualizar_categoria(categoria: schemas.CategoriaCreate, id: int = Path(..., gt=0)):
    actualizada = services.actualizar_total(id, categoria)
    if not actualizada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return actualizada


# ---------------------------------------------------------
# BORRADO LÓGICO
# Método: PUT | Endpoint: /categorias/{id}/desactivar | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}/desactivar",
    response_model=schemas.CategoriaRead,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(id: int = Path(..., gt=0)):
    desactivada = services.desactivar(id)
    if not desactivada:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Categoría no encontrada"
        )
    return desactivada
