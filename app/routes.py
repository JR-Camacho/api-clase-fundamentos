from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas import ItemCreate, ItemUpdate, ItemResponse

router = APIRouter(prefix="/items", tags=["Items"])

# Almacenamiento temporal en memoria
db_items: List[dict] = []
contador_id = 1

@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def crear_item(item: ItemCreate):
    """
    Funcion de creacion de un item. Recibe un objeto ItemCreate y devuelve el item creado con su ID asignado.
    args:
        item (ItemCreate): Objeto que contiene los datos del item a crear.
    returns:
        dict: Diccionario que representa el item creado, incluyendo su ID.
    """

    global contador_id
    nuevo_item = {"id": contador_id, **item.model_dump()}
    db_items.append(nuevo_item)
    contador_id += 1
    return nuevo_item

@router.get("/", response_model=List[ItemResponse])
def listar_items():
    return db_items

@router.get("/{item_id}", response_model=ItemResponse)
def obtener_item(item_id: int):
    for item in db_items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")

@router.put("/{item_id}", response_model=ItemResponse)
def actualizar_item(item_id: int, datos: ItemUpdate):
    for item in db_items:
        if item["id"] == item_id:
            actualizaciones = datos.model_dump(exclude_unset=True)
            item.update(actualizaciones)
            return item
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_item(item_id: int):
    for index, item in enumerate(db_items):
        if item["id"] == item_id:
            db_items.pop(index)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item no encontrado")