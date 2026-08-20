"""
Prueba puntual: validador de politica minima de seguridad para contrasenas.
No forma parte de un proyecto en equipo, es solo un script de verificacion rapida.
"""


def validar_contrasena_segura(contrasena):
    """
    Valida si una contrasena cumple una politica minima de seguridad.

    Recibe:
        contrasena (str): la contrasena a validar.

    Devuelve:
        tuple[bool, str]: una tupla donde el primer valor indica si la
        contrasena es valida, y el segundo es un mensaje explicando el
        motivo (ya sea de exito o del primer requisito incumplido).
    """
    if not isinstance(contrasena, str) or contrasena == "":
        return False, "La contrasena no puede estar vacia."

    if len(contrasena) < 8:
        return False, "La contrasena debe tener al menos 8 caracteres."

    tieneMayuscula = any(caracter.isupper() for caracter in contrasena)
    if not tieneMayuscula:
        return False, "La contrasena debe incluir al menos una letra mayuscula."

    tieneNumero = any(caracter.isdigit() for caracter in contrasena)
    if not tieneNumero:
        return False, "La contrasena debe incluir al menos un numero."

    return True, "La contrasena cumple la politica minima de seguridad."


if __name__ == "__main__":
    casosDePrueba = [
        ("Valida123", "contrasena valida que cumple todo"),
        ("Ab1", "contrasena demasiado corta"),
        ("minuscula123", "contrasena sin mayuscula"),
        ("SinNumero", "contrasena sin numero"),
        ("", "contrasena vacia"),
    ]

    for contrasenaDePrueba, descripcion in casosDePrueba:
        esValida, mensaje = validar_contrasena_segura(contrasenaDePrueba)
        print(f"Caso: {descripcion}")
        print(f"  Entrada: {contrasenaDePrueba!r}")
        print(f"  Resultado: {'VALIDA' if esValida else 'INVALIDA'} -> {mensaje}")
        print()
