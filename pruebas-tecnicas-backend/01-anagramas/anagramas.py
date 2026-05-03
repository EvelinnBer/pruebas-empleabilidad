"""
Ejercicio 1: Agrupador de anagramas
Dado un arreglo de palabras, agrupa las que son anagramas en sublistas.

Estrategia:
- Dos palabras son anagramas si al ordenar sus letras alfabéticamente producen
  la misma clave.
- Usamos un diccionario donde la clave es la palabra ordenada y el valor es
  la lista de palabras que comparten esa clave.

Complejidad:
- Tiempo: O(n * k * log k), donde n = cantidad de palabras, k = longitud máxima
- Espacio: O(n * k)
"""

from typing import List
from collections import defaultdict


def get_key(word: str) -> str:
    """
    Genera la clave de agrupación para una palabra.
    Ordena las letras alfabéticamente (ignorando mayúsculas).
    Ejemplo: 'eat' -> 'aet', 'tea' -> 'aet'
    """
    return "".join(sorted(word.lower()))


def group_anagrams(words: List[str]) -> List[List[str]]:
    """
    Agrupa las palabras que son anagramas entre sí.

    Args:
        words: Lista de palabras a analizar.

    Returns:
        Lista de listas, donde cada sublista contiene palabras que son
        anagramas entre sí.
    """
    if not words:
        return []

    groups: dict[str, List[str]] = defaultdict(list)

    for word in words:
        key = get_key(word)
        groups[key].append(word)

    return list(groups.values())
