---
name: lp-experiment
description: Diseña, abre, sigue y cierra experimentos de LilPipeTv (una variable cambiada, métrica y decisión definidas antes). Úsala para "probemos algo distinto", "¿qué pasa si…?", cuando un formato falla repetidamente o al revisar experimentos abiertos.
---

# lp-experiment

Trabaja desde `lilpipetv/`.

1. Ver abiertos: `python3 tools/kb.py search experimento --type experimento`.
2. Abrir: `python3 tools/kb.py new learning/experiments exp-NNN-<slug> --type experimento --title "EXP-NNN: ..."`; añadir `deadline: AAAA-MM-DD` al front matter. Escribir hipótesis, la única variable que cambia, lo que se mantiene, la métrica (vistas a 7 días frente a la mediana del día; retención si el usuario la comparte) y la regla de decisión.
3. Vincular el experimento en el `brief.md` del video que lo corre.
4. Cerrar: `status: cerrado`, resultado con números, y actualizar las entradas de `knowledge/` afectadas (subir o bajar confianza). Un experimento con un solo video es una pista, no una regla.
5. `python3 tools/kb.py index`; `python3 tools/audit.py` avisa de los vencidos.
