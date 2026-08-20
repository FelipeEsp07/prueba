"""
Ejercicio de estadística descriptiva básica.

Este script implementa manualmente (sin usar el módulo `statistics` de la
librería estándar) el cálculo de tres medidas fundamentales de un conjunto
de datos numéricos:

    1. Media (promedio aritmético)
    2. Mediana
    3. Desviación estándar (poblacional y muestral)

Se implementa "a mano" en lugar de usar `statistics.mean/median/stdev`
porque el objetivo del ejercicio es demostrar y explicar el razonamiento
matemático detrás de cada fórmula, no solo invocar una función ya hecha.
"""

from typing import Sequence


def calcular_media(numeros: Sequence[float]) -> float:
    """
    Calcula la media aritmética (promedio) de una lista de números.

    Fórmula:  media = (suma de todos los valores) / (cantidad de valores)

    Parámetros:
        numeros: secuencia de números (int o float), no vacía.

    Retorna:
        La media aritmética como float.

    Lanza:
        ValueError: si la lista está vacía, ya que la media no está
        definida cuando no hay datos (división entre cero).
    """
    if len(numeros) == 0:
        raise ValueError("No se puede calcular la media de una lista vacía.")

    # n representa la cantidad de observaciones: notación estándar en estadística.
    n = len(numeros)
    return sum(numeros) / n


def calcular_mediana(numeros: Sequence[float]) -> float:
    """
    Calcula la mediana de una lista de números: el valor que queda
    exactamente en el centro de los datos una vez ordenados.

    Razonamiento:
        - Si la cantidad de datos (n) es impar, la mediana es el valor
          que está justo en la posición central de la lista ordenada.
        - Si n es par, no existe un único valor central, así que la
          mediana se define como el promedio de los dos valores
          centrales.

    Parámetros:
        numeros: secuencia de números (int o float), no vacía.

    Retorna:
        La mediana como float.

    Lanza:
        ValueError: si la lista está vacía.
    """
    if len(numeros) == 0:
        raise ValueError("No se puede calcular la mediana de una lista vacía.")

    numeros_ordenados = sorted(numeros)
    n = len(numeros_ordenados)
    posicion_central = n // 2

    if n % 2 == 1:
        # Cantidad impar de elementos: el valor central único es la mediana.
        return float(numeros_ordenados[posicion_central])

    # Cantidad par de elementos: se promedian los dos valores centrales.
    valor_inferior = numeros_ordenados[posicion_central - 1]
    valor_superior = numeros_ordenados[posicion_central]
    return (valor_inferior + valor_superior) / 2


def calcular_desviacion_estandar(numeros: Sequence[float], es_muestra: bool = True) -> float:
    """
    Calcula la desviación estándar de una lista de números: una medida
    de qué tan dispersos están los datos respecto a su media.

    Razonamiento matemático:
        1. Se calcula la media de los datos.
        2. Se calcula la diferencia de cada valor respecto a la media
           (desviación) y se eleva al cuadrado, para que las
           desviaciones negativas no se cancelen con las positivas.
        3. Se promedian esas diferencias al cuadrado, obteniendo la
           varianza.
        4. La desviación estándar es la raíz cuadrada de la varianza,
           para volver a la misma unidad de medida que los datos
           originales (al cuadrado en la varianza, lineal en la
           desviación estándar).

    Sobre el divisor (n vs. n-1):
        - Si `es_muestra` es True (valor por defecto), se usa (n - 1)
          en el denominador. Esta es la "corrección de Bessel": cuando
          los datos son una MUESTRA de una población más grande, dividir
          entre (n - 1) en lugar de n produce un estimador insesgado de
          la varianza poblacional real. Es el comportamiento por
          defecto de `statistics.stdev` en Python.
        - Si `es_muestra` es False, se asume que los datos representan
          a TODA la población, y se divide entre n (equivalente a
          `statistics.pstdev`).

    Parámetros:
        numeros: secuencia de números (int o float).
        es_muestra: True para desviación estándar muestral (n-1),
            False para desviación estándar poblacional (n).

    Retorna:
        La desviación estándar como float.

    Lanza:
        ValueError: si la lista está vacía, o si tiene un solo elemento
        y se pide la versión muestral (división entre cero, ya que
        n - 1 = 0).
    """
    if len(numeros) == 0:
        raise ValueError("No se puede calcular la desviación estándar de una lista vacía.")

    n = len(numeros)
    if es_muestra and n == 1:
        raise ValueError(
            "La desviación estándar muestral requiere al menos 2 datos "
            "(el divisor n-1 sería cero con un solo dato)."
        )

    media = calcular_media(numeros)

    # Suma de las diferencias al cuadrado respecto a la media.
    suma_diferencias_al_cuadrado = sum((valor - media) ** 2 for valor in numeros)

    divisor = (n - 1) if es_muestra else n
    varianza = suma_diferencias_al_cuadrado / divisor

    return varianza ** 0.5


if __name__ == "__main__":
    # Conjunto de datos de ejemplo: el mismo usado como caso clásico de
    # referencia en el artículo de Wikipedia sobre desviación estándar,
    # lo que permite verificar los resultados contra valores conocidos.
    datos_de_ejemplo = [2, 4, 4, 4, 5, 5, 7, 9]

    print("Datos de ejemplo:", datos_de_ejemplo)
    print()

    media_calculada = calcular_media(datos_de_ejemplo)
    print(f"Media:                        {media_calculada}")
    print("  Verificación manual: (2+4+4+4+5+5+7+9) / 8 = 40 / 8 = 5.0")
    print()

    mediana_calculada = calcular_mediana(datos_de_ejemplo)
    print(f"Mediana:                      {mediana_calculada}")
    print("  Verificación manual: ordenados [2,4,4,4,5,5,7,9], n=8 (par)")
    print("  -> promedio de las posiciones centrales (4 y 5) = (4+5)/2 = 4.5")
    print()

    desviacion_poblacional = calcular_desviacion_estandar(datos_de_ejemplo, es_muestra=False)
    print(f"Desviación estándar poblacional: {desviacion_poblacional}")
    print("  Verificación manual: varianza = 32/8 = 4.0  ->  raíz(4.0) = 2.0")
    print()

    desviacion_muestral = calcular_desviacion_estandar(datos_de_ejemplo, es_muestra=True)
    print(f"Desviación estándar muestral:    {desviacion_muestral}")
    print("  Verificación manual: varianza = 32/7 ~= 4.5714  ->  raíz ~= 2.1381")
