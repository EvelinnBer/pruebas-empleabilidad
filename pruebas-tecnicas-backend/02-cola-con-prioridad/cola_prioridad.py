"""
Ejercicio 2: Simulador de sistema de colas con prioridad

Contexto: sistema de atención al cliente de un banco con tres niveles:
  - 1: VIP (mayor prioridad)
  - 2: Preferencial
  - 3: Regular (menor prioridad)

Si dos clientes tienen la misma prioridad, se atiende primero al que llegó antes
(orden de llegada = orden de inserción).

Estrategia (sin heapq):
- Se mantiene una lista interna de tuplas (prioridad, orden_llegada, nombre).
- dequeue() busca el elemento con menor valor de prioridad (y menor orden si hay
  empate) usando una búsqueda lineal — O(n) — lo que es aceptable para este
  escenario y evita usar heapq según los requisitos.
"""

from typing import Optional


class CustomerQueue:
    def __init__(self):
        # Cada elemento: (prioridad, orden_llegada, nombre)
        self._queue: list[tuple[int, int, str]] = []
        self._counter: int = 0  # Contador de llegada para desempatar

    def enqueue(self, name: str, priority: int) -> None:
        """
        Agrega un cliente a la cola.

        Args:
            name: Nombre del cliente.
            priority: Nivel de prioridad (1=VIP, 2=Preferencial, 3=Regular).
        """
        self._queue.append((priority, self._counter, name))
        self._counter += 1

    def dequeue(self) -> Optional[str]:
        """
        Remueve y retorna el nombre del siguiente cliente a atender.
        Criterio: menor número de prioridad primero; en empate, el que llegó antes.

        Returns:
            Nombre del cliente, o None si la cola está vacía.
        """
        if not self._queue:
            return None

        # Encontrar el índice del cliente con mayor prioridad (menor valor)
        # En caso de empate, el menor orden_llegada gana automáticamente
        best_index = 0
        for i in range(1, len(self._queue)):
            current = self._queue[i]
            best = self._queue[best_index]
            # Comparar (prioridad, orden_llegada) — tuplas se comparan lexicográficamente
            if (current[0], current[1]) < (best[0], best[1]):
                best_index = i

        priority, order, name = self._queue.pop(best_index)
        return name

    def is_empty(self) -> bool:
        """Retorna True si la cola no tiene clientes."""
        return len(self._queue) == 0

    def size(self) -> int:
        """Retorna la cantidad de clientes en la cola."""
        return len(self._queue)
