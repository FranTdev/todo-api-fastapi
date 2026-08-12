from typing import List, Optional
from sqlmodel import Session, select
from app.models.tarea import Tarea
from app.schemas.tarea import TareaCrear, TareaActualizar

def get_tarea_by_id(session: Session, tarea_id: int) -> Optional[Tarea]:
    return session.get(Tarea, tarea_id)

def get_tareas(session: Session, skip: int = 0, limit: int = 100) -> List[Tarea]:
    statement = select(Tarea).offset(skip).limit(limit)
    return session.exec(statement).all()

def create_tarea(session: Session, tarea_in: TareaCrear) -> Tarea:
    db_tarea = Tarea.model_validate(tarea_in)
    session.add(db_tarea)
    session.commit()
    session.refresh(db_tarea)
    return db_tarea

def update_tarea(session: Session, db_tarea: Tarea, tarea_in: TareaActualizar) -> Tarea:
    datos_actualizados = tarea_in.model_dump(exclude_unset=True)
    db_tarea.sqlmodel_update(datos_actualizados)
    session.add(db_tarea)
    session.commit()
    session.refresh(db_tarea)
    return db_tarea

def delete_tarea(session: Session, tarea_id: int) -> None:
    session.delete(get_tarea_by_id(session, tarea_id))
    session.commit()

