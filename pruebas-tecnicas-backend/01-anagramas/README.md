# 01 - Agrupador de Anagramas

## Descripción

Dado un arreglo de palabras, agrupa las que son anagramas entre sí en sublistas.

**Ejemplo:**
```
Entrada: ["eat", "tea", "tan", "ate", "nat", "bat"]
Salida:  [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
```

## Estrategia

Dos palabras son anagramas si contienen exactamente las mismas letras.
La clave de agrupación es la palabra con sus letras **ordenadas alfabéticamente**:

```
"eat" → sorted → "aet"
"tea" → sorted → "aet"  ← mismo grupo
"ate" → sorted → "aet"  ← mismo grupo
```

Se usa un `defaultdict` para acumular cada palabra bajo su clave, logrando una
solución en tiempo **O(n · k · log k)** sin necesidad de comparar cada par de palabras.

## Estructura

```
01-anagramas/
├── anagramas.py       # Solución principal
├── test_anagramas.py  # Pruebas unitarias
└── README.md
```

## Ejecución

```bash
# Correr las pruebas
python -m pytest test_anagramas.py -v

# O con unittest directamente
python -m unittest test_anagramas.py -v
```
