# Sistema inteligente basado en reglas para rutas de transporte

**Curso – Actividad 3: Sistemas inteligentes basados en conocimiento**

Este proyecto implementa un **sistema inteligente** que, a partir de una **base de conocimiento expresada como reglas lógicas**, encuentra la **mejor ruta** entre un punto A y un punto B en un sistema de transporte masivo local (ej.: TransMilenio/SITP en Bogotá).

## Enfoque

- **Base de conocimiento (BK):** conjunto de **hechos** y **reglas** tipo Horn (conectividad, líneas, tiempos, transbordos).
- **Motor de inferencia:** reglas operativizadas en Python (forward chaining simple + consultas).
- **Búsqueda heurística (A\*):** sobre el grafo inferido por la BK, con heurística geodésica (Haversine) y función objetivo configurable (tiempo, costo, transbordos).

> Aunque el proyecto está en Python, el diseño **emula un sistema experto** clásico: *Hechos + Reglas + Motor de Inferencia + Búsqueda*.

## Estructura

```
ia_rutas_reglas/
├─ main.py              # CLI para ejecutar consultas de ruta
├─ kb.py                # Hechos: estaciones, líneas, conexiones (con tiempos/costos)
├─ rules.py             # Reglas lógicas (predicados) implementadas en Python
├─ search.py            # Implementación de A* y funciones objetivo
├─ examples.md          # Ejemplos de uso
├─ tests_demo.py        # Pruebas rápidas / ejemplos programáticos
└─ requirements.txt     # (vacío) – usa solo la librería estándar
```

## Instalar y ejecutar

Requiere **Python 3.9+**. No hay dependencias externas.

```bash
cd ia_rutas_reglas
python3 main.py --from "Portal Norte" --to "Universidades" --objective time
```

Opciones:
- `--objective {time,transfers,cost}`: criterio de optimización.
- `--show-path`: imprime la secuencia completa de estaciones.
- `--show-explanations`: muestra *trazas de reglas* (cómo se infirió la ruta).
- `--list-stations`: lista estaciones disponibles.
- `--list-lines`: lista líneas disponibles.

## Cómo adaptar a tu ciudad

Edita `kb.py`:
1. Añade estaciones (nombre, lat, lon).
2. Define líneas (ej.: *BRT*, *Alimentador*, *Metro*).
3. Agrega conexiones con **tiempo** y **costo estimado**. El sistema genera reglas de transbordo automáticamente donde las líneas comparten estación.

## Justificación académica (resumen)

- **Representación del conocimiento:** hechos `station/3`, `line/2`, `serves/2`, `connected/6`; reglas `reachable/2`, `same_line/2`, `transfer/3`, `edge_cost/4`.
- **Motor de inferencia:** materializa relaciones derivadas (p. ej., transbordos) y valida predicados durante la búsqueda.
- **Estrategias de búsqueda:** **A\*** con heurística geodésica admisible; costo compuesto parametrizable.
- **Ventaja:** separa conocimiento (BK) del control (búsqueda), cumpliendo el enfoque de **sistemas basados en reglas** del curso.

## Licencia

MIT. Usa y modifica libremente citando la fuente.
