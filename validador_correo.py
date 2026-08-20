"""Módulo de validación de formato de correo electrónico."""

import re

PATRON_CORREO_ELECTRONICO = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def validar_correo_electronico(correo):
    """
    Valida si un string tiene formato de correo electrónico correcto.

    Recibe:
        correo (str): el texto a validar como dirección de correo.

    Devuelve:
        bool: True si el texto cumple el formato usuario@dominio.tld
        (sin espacios y con al menos un punto en la parte del dominio),
        False en cualquier otro caso, incluyendo entradas vacías o que
        no sean de tipo str.
    """
    if not isinstance(correo, str) or correo == "":
        return False

    return bool(PATRON_CORREO_ELECTRONICO.match(correo))


if __name__ == "__main__":
    casos_de_prueba = [
        ("correo válido típico", "usuario@dominio.com"),
        ("correo sin arroba", "usuariodominio.com"),
        ("correo sin dominio", "usuario@"),
        ("correo con espacios", "usuario @dominio.com"),
        ("correo vacío", ""),
    ]

    for descripcion, correo_de_prueba in casos_de_prueba:
        es_valido = validar_correo_electronico(correo_de_prueba)
        print(f"{descripcion:25} -> entrada={correo_de_prueba!r:25} valido={es_valido}")
