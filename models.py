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
    def nombre_solo_texto(cls, v):
        # Lista blanca: defensa en profundidad. El frontend mete el nombre directo
        # en innerHTML (alerta ZAP 40014, XSS persistente): se rechaza en el servidor.
        if not NOMBRE_VALIDO.fullmatch(v):
            raise ValueError("el nombre solo puede tener letras, números, espacios y los signos . , -")
        return v


class MatrixOut(MatrixCreate):
    id: int


class TransformacionCreate(BaseModel):
    tx: float = 0
    ty: float = 0
    tz: float = 0
    rx: float = 0
    ry: float = 0
    rz: float = 0
