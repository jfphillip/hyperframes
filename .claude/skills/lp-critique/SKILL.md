---
name: lp-critique
description: Autocrítica de un Short de LilPipeTv con 5 críticos (creativo, retención, audiovisual, estrategia, técnico), puntuación 0-100 con evidencia observable y veredicto ENTREGAR, MEJORAR o REPENSAR. Úsala antes de entregar cualquier video o cuando el usuario pida "critica", "revisa" o "¿está listo?".
---

# lp-critique

Trabaja desde `lilpipetv/`. Criterios y umbrales: `lilpipetv/system/rubrica.json` y `lilpipetv/system/critica.md`.

1. Evidencia objetiva primero: `python3 tools/review.py <video.mp4> --project <nombre>`. Abrir `review/contact-sheet.png` y `review/frame-0s.png`, `frame-1s.png`, `frame-3s.png` y mirarlos.
2. `python3 tools/critique.py template <nombre> --round N`.
3. Llenar los 25 criterios: `score` 0-20, `evidence` observable (tiempo, archivo, métrica, cita o entrada de memoria; nunca una predicción de vistas), `fix` si la nota es menor de 16. El crítico de retención mira como alguien que no sabe nada y está pasando videos.
4. `python3 tools/critique.py score <nombre>/review/critica-rN.json`. El resultado se añade al registro del proyecto.
5. MEJORAR: arreglar de menor a mayor nota y repetir. REPENSAR (ronda 3 sin aprobar): cambiar la idea o enseñar el video al usuario con los problemas por escrito.
