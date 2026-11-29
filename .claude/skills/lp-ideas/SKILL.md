---
name: lp-ideas
description: Motor de ideas de LilPipeTv. Úsala para "dame ideas", "qué video hacemos", "siguiente video" o para puntuar una idea del usuario. Cruza patrones con evidencia y dolores del público, puntúa sobre 100 y entrega fichas completas; guarda todo en el banco de ideas.
---

# lp-ideas

Trabaja desde `lilpipetv/`. Proceso y tabla de puntos: `lilpipetv/system/ideas.md`.

1. `python3 tools/kb.py search ideas`, `kb.py search <formato>` y `kb.py search --type preferencia formato`: leer el banco de ideas, las preferencias y los experimentos fallidos.
2. Usar el último snapshot y los informes de `learning/research-history/` (si están viejos, correr `/lp-research` primero).
3. Generar al menos 10 ideas, descartar las que repiten un fracaso sin cambiar la variable que falló, puntuar con la tabla (evidencia 25, identificación 20, gancho 15, ventaja 15, conversación 10, viabilidad 10, serie 5).
4. Entregar las 3 mejores con ficha completa (título, primer fotograma, gancho 0-3 s, estructura, formato, evidencia con fecha, riesgo, experimento que enseña algo aunque falle).
5. Actualizar `knowledge/creative-ideas/banco-de-ideas.md` (estado de cada idea) y `kb.py index`.

Criterio propio: si una idea es floja, decirlo con la puntuación y proponer una mejor. Si el usuario insiste, hacer la suya lo mejor posible. La skill `video-perfecto-youtube` del usuario sirve para título, miniatura y guion de la idea elegida.
