"""
Pruebas unitarias para el simulador de cola con prioridad.
Ejecutar con: python -m pytest test_cola_prioridad.py -v
"""

import unittest
from cola_prioridad import CustomerQueue


class TestCustomerQueue(unittest.TestCase):

    def test_caso_del_enunciado(self):
        """Reproduce exactamente el ejemplo del enunciado."""
        cq = CustomerQueue()
        cq.enqueue("Alice", 3)
        cq.enqueue("Bob", 2)
        cq.enqueue("Charlie", 1)
        cq.enqueue("Dave", 2)

        self.assertEqual(cq.dequeue(), "Charlie")  # VIP
        self.assertEqual(cq.dequeue(), "Bob")       # Preferencial, llegó antes que Dave
        self.assertEqual(cq.dequeue(), "Dave")      # Preferencial, llegó después
        self.assertEqual(cq.dequeue(), "Alice")     # Regular
        self.assertIsNone(cq.dequeue())             # Cola vacía

    def test_cola_vacia(self):
        """dequeue() sobre cola vacía debe retornar None."""
        cq = CustomerQueue()
        self.assertIsNone(cq.dequeue())

    def test_un_solo_cliente(self):
        """Un solo cliente siempre es el primero en salir."""
        cq = CustomerQueue()
        cq.enqueue("Solo", 2)
        self.assertEqual(cq.dequeue(), "Solo")
        self.assertIsNone(cq.dequeue())

    def test_misma_prioridad_orden_llegada(self):
        """Con misma prioridad, se respeta el orden de llegada (FIFO)."""
        cq = CustomerQueue()
        cq.enqueue("Primero", 2)
        cq.enqueue("Segundo", 2)
        cq.enqueue("Tercero", 2)

        self.assertEqual(cq.dequeue(), "Primero")
        self.assertEqual(cq.dequeue(), "Segundo")
        self.assertEqual(cq.dequeue(), "Tercero")

    def test_vip_salta_todos(self):
        """Un VIP insertado al final debe salir primero."""
        cq = CustomerQueue()
        cq.enqueue("Regular1", 3)
        cq.enqueue("Regular2", 3)
        cq.enqueue("VIP", 1)

        self.assertEqual(cq.dequeue(), "VIP")

    def test_multiples_dequeue_vaciando_cola(self):
        """Verificar que la cola queda correctamente vacía tras varios dequeue."""
        cq = CustomerQueue()
        cq.enqueue("A", 1)
        cq.enqueue("B", 3)

        cq.dequeue()
        cq.dequeue()

        self.assertTrue(cq.is_empty())
        self.assertEqual(cq.size(), 0)

    def test_size_e_is_empty(self):
        """Verificar los métodos auxiliares size() e is_empty()."""
        cq = CustomerQueue()
        self.assertTrue(cq.is_empty())
        self.assertEqual(cq.size(), 0)

        cq.enqueue("X", 1)
        self.assertFalse(cq.is_empty())
        self.assertEqual(cq.size(), 1)

        cq.enqueue("Y", 2)
        self.assertEqual(cq.size(), 2)

        cq.dequeue()
        self.assertEqual(cq.size(), 1)

    def test_todos_vip(self):
        """Todos con prioridad VIP: se atienden en orden de llegada."""
        cq = CustomerQueue()
        nombres = ["Ana", "Luis", "Marta"]
        for nombre in nombres:
            cq.enqueue(nombre, 1)

        for nombre in nombres:
            self.assertEqual(cq.dequeue(), nombre)


if __name__ == "__main__":
    unittest.main()
