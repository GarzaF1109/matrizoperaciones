import pytest
from pydantic import ValidationError

from models import MatrixCreate


@pytest.mark.parametrize("nombre", ["Matriz A", "Área 2", "rotación-1, prueba", "Identidad 3x3"])
def test_nombres_de_texto_se_aceptan(nombre):
    m = MatrixCreate(nombre=nombre, datos=[[1, 2], [3, 4]])
    assert m.nombre == nombre


@pytest.mark.parametrize(
    "nombre",
    [
        "<img src=x onerror=alert(1)>",  # el ataque que usó ZAP (alerta 40014)
        "<script>alert(1);</script>",
        '"; DROP TABLE x; --',
    ],
)
def test_nombres_con_html_o_simbolos_se_rechazan(nombre):
    with pytest.raises(ValidationError, match="letras, números"):
        MatrixCreate(nombre=nombre, datos=[[1, 2], [3, 4]])
