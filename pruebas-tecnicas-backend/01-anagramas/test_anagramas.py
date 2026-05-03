"""
Pruebas unitarias para el agrupador de anagramas.
Ejecutar con: python -m pytest test_anagramas.py -v
"""

import unittest
from anagramas import group_anagrams


class TestGroupAnagrams(unittest.TestCase):

    def test_caso_base(self):
        """Caso del enunciado: mezcla de anagramas y palabras únicas."""
        entrada = ["eat", "tea", "tan", "ate", "nat", "bat"]
        resultado = group_anagrams(entrada)

        # Convertimos a conjuntos para comparar sin importar el orden
        resultado_sets = [set(grupo) for grupo in resultado]

        self.assertIn({"eat", "tea", "ate"}, resultado_sets)
        self.assertIn({"tan", "nat"}, resultado_sets)
        self.assertIn({"bat"}, resultado_sets)
        self.assertEqual(len(resultado), 3)

    def test_lista_vacia(self):
        """Lista vacía debe retornar lista vacía."""
        self.assertEqual(group_anagrams([]), [])

    def test_un_solo_elemento(self):
        """Lista con un solo elemento retorna una sola sublista."""
        resultado = group_anagrams(["abc"])
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0], ["abc"])

    def test_palabras_iguales(self):
        """Palabras idénticas son anagramas entre sí."""
        resultado = group_anagrams(["abc", "abc"])
        self.assertEqual(len(resultado), 1)
        self.assertEqual(set(resultado[0]), {"abc"})

    def test_sin_anagramas(self):
        """Palabras sin ningún anagrama en común forman grupos individuales."""
        entrada = ["abc", "def", "ghi"]
        resultado = group_anagrams(entrada)
        self.assertEqual(len(resultado), 3)
        for grupo in resultado:
            self.assertEqual(len(grupo), 1)

    def test_mayusculas_ignoradas(self):
        """La comparación debe ignorar mayúsculas y minúsculas."""
        resultado = group_anagrams(["Eat", "tea", "ATE"])
        self.assertEqual(len(resultado), 1)
        self.assertEqual(len(resultado[0]), 3)

    def test_todas_anagramas(self):
        """Todas las palabras son anagramas entre sí."""
        entrada = ["abc", "bca", "cab", "bac"]
        resultado = group_anagrams(entrada)
        self.assertEqual(len(resultado), 1)
        self.assertEqual(set(resultado[0]), set(entrada))


if __name__ == "__main__":
    unittest.main()
