from typing import Optional
from sqlmodel import SQLModel, Field

class Tarea(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str = Field(index=True) #TODO Preguntar
    descripcion: Optional[str] = None
    completada: bool = Field(default=False)

    