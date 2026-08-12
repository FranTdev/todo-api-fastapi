from typing import Optional
from sqlmodel import SQLModel

class TareaBase(SQLModel):
    titulo: str
    descripcion: Optional[str] = None
    completada: bool = False

class TareaCrear(TareaBase):
    pass

class TareaActualizar(SQLModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    completada: Optional[bool] = None

class TareaRespuesta(TareaBase):
    id: int

#NECESITO ENTENDER ESTO MEJORs