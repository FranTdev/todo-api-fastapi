from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session

from app.api.deps import get_db
from app.schemas.tarea import TareaCrear, TareaActualizar, TareaRespuesta
from app.crud import crud_tarea


router = APIRouter()


@router.post("/", response_model=TareaRespuesta, status_code=status.HTTP_201_CREATED)
def crear_tarea(
    tarea_in: TareaCrear,
    session: Session = Depends(get_db)
):
    """
    Crear una nueva tarea en la base de datos.
    """
    return crud_tarea.create_tarea(session=session, tarea_in=tarea_in)


@router.get("/", response_model=List[TareaRespuesta])
def obtener_tareas(
    session: Session = Depends(get_db)
):
    """
    Obtener todas las tareas de la base de datos.
    """
    return crud_tarea.get_tareas(session=session)


@router.get("/{tarea_id}", response_model=TareaRespuesta)
def obtener_tarea_por_id(
    tarea_id: int,
    session: Session = Depends(get_db)
):
    """
    Obtener una tarea específica por su ID.
    """
    tarea = crud_tarea.get_tarea_by_id(session=session, tarea_id=tarea_id)
    if not tarea:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarea no encontrada")
    return tarea


@router.delete("/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_tarea(
    tarea_id: int,
    session: Session = Depends(get_db)
):
    """
    Eliminar una tarea específica por su ID.
    """
    tarea = crud_tarea.get_tarea_by_id(session=session, tarea_id=tarea_id)
    if not tarea:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarea no encontrada")
    crud_tarea.delete_tarea(session=session, tarea_id=tarea_id)
    return None

@router.patch("/{tarea_id}", response_model=TareaRespuesta)
def actualizar_tarea(
    tarea_id: int,
    tarea_in: TareaActualizar,
    session: Session = Depends(get_db)
):
    """
    Actualizar una tarea específica por su ID.
    """
    db_tarea = crud_tarea.get_tarea_by_id(session=session, tarea_id=tarea_id)
    if not db_tarea:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarea no encontrada")
    return crud_tarea.update_tarea(session=session, db_tarea=db_tarea, tarea_in=tarea_in)