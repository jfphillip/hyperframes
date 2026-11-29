---
id: rendimiento-render
title: "Tiempos de render y cómo no bloquear la sesión"
type: hecho
confidence: alta
source: "Renders de la sesión (noviembre 2026) y prueba de la plantilla 2026-11-29"
context: "Planificar renders"
evidence: "Escenas de aldea: ~1 s por fotograma en CPU (60 s de video ≈ 30-40 min). Plantilla short-mc: 120 fotogramas en 32 s de captura"
limitations: "Sin GPU en el contenedor; los tiempos dependen de la escena"
results: "Renders largos siempre en segundo plano"
updated: 2026-11-29
tags: [render, rendimiento, instancing, check]
summary: "~1 s/fotograma en 3D pesado: render en segundo plano, snapshots antes del render completo"
---

# Tiempos de render y cómo no bloquear la sesión

- Agrupar cubos estáticos en `InstancedMesh` por material (`Blocks.add` + `flush`).
- Sombras pequeñas o apagadas.
- `npx hyperframes check` agota el tiempo en escenas pesadas: validar con `snapshot --at` y revisar las imágenes.
- Lanzar `render` en segundo plano y seguir trabajando.
