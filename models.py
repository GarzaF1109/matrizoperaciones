import re

from pydantic import BaseModel, field_validator

# Letras (con acentos y ñ), números, espacios y los signos . , -
NOMBRE_VALIDO = re.compile(r"[\w .,-]*")


class MatrixCreate(BaseModel):
    nombre: str
    datos: list[list[float]]

    @field_validator("datos")
    @classmethod
    def filas_parejas(cls, v):
        largos = {len(fila) for fila in v}
        if len(largos) != 1:
            raise ValueError("todas las filas deben tener el mismo largo")
        return v

    @field_validator("nombre")
    @classmethod
    def nombre_sin_espacios_extra(cls, v):
        # Permite nombres con formato libre para matrices importadas de otros sistemas
        return v.strip()


class MatrixOut(MatrixCreate):
    id: int


class TransformacionCreate(BaseModel):
    tx: float = 0
    ty: float = 0
    tz: float = 0
    rx: float = 0
    ry: float = 0
    rz: float = 0
