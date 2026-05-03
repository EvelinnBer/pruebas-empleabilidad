# 02 - Simulador de Cola con Prioridad

## Descripción

Sistema de atención al cliente de un banco con tres niveles de prioridad:

| Prioridad | Tipo         |
|-----------|--------------|
| 1         | VIP          |
| 2         | Preferencial |
| 3         | Regular      |

Los clientes se atienden primero por nivel de prioridad y, ante un empate,
por orden de llegada (FIFO).

## Estrategia

Se mantiene una lista interna de tuplas `(prioridad, orden_llegada, nombre)`.

- `enqueue` agrega al final en O(1).
- `dequeue` hace una búsqueda lineal O(n) para encontrar el cliente con mayor
  prioridad. Se comparan tuplas `(prioridad, orden_llegada)` directamente, lo que
  garantiza el desempate por llegada sin lógica extra.

No se usa `heapq` ni ninguna librería externa de colas, según los requisitos.

## Estructura

```
02-cola-con-prioridad/
├── cola_prioridad.py       # Clase CustomerQueue
├── test_cola_prioridad.py  # Pruebas unitarias (8 casos)
└── README.md
```

## Ejecución

```bash
# Correr las pruebas
python -m pytest test_cola_prioridad.py -v

# O con unittest directamente
python -m unittest test_cola_prioridad.py -v
```

## Ejemplo de uso

```python
from cola_prioridad import CustomerQueue

cq = CustomerQueue()
cq.enqueue("Alice", 3)
cq.enqueue("Bob", 2)
cq.enqueue("Charlie", 1)
cq.enqueue("Dave", 2)

print(cq.dequeue())  # Charlie (VIP)
print(cq.dequeue())  # Bob     (Preferencial, llegó primero)
print(cq.dequeue())  # Dave    (Preferencial)
print(cq.dequeue())  # Alice   (Regular)
print(cq.dequeue())  # None    (cola vacía)
```
