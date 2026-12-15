from typing import Optional
from pydantic import field_validator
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

    # titulo and completada are NOT NULL in the table: null would end in a 500 error.
    @field_validator("titulo", "completada")
    @classmethod
    def no_null(cls, value):
        if value is None:
            raise ValueError("cannot be null")
        return value

class TareaRespuesta(TareaBase):
    id: int

#NECESITO ENTENDER ESTO MEJORs