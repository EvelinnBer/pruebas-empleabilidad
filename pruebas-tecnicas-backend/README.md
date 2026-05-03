# Pruebas Técnicas - Desarrollador Jr. Backend

Soluciones a las pruebas técnicas del curso **Estrategias para la empleabilidad en sistemas**
— Universidad Francisco de Paula Santander.

## Ejercicios

| Carpeta                   | Problema                          | Lenguaje |
|---------------------------|-----------------------------------|----------|
| `01-anagramas/`           | Agrupador de anagramas            | Python   |
| `02-cola-con-prioridad/`  | Simulador de cola con prioridad   | Python   |

## Requisitos

- Python 3.10+
- pytest (opcional, para correr tests con reporte detallado)

```bash
pip install pytest
```

## Correr todas las pruebas

Desde la raíz del repositorio:

```bash
python -m pytest --tb=short -v
```

O ejercicio por ejercicio:

```bash
# Anagramas
cd 01-anagramas
python -m pytest test_anagramas.py -v

# Cola con prioridad
cd 02-cola-con-prioridad
python -m pytest test_cola_prioridad.py -v
```
