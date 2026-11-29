---
id: herramientas-descartadas
title: "Herramientas y caminos que no funcionaron"
type: hecho
confidence: alta
source: "Errores de la sesión de noviembre 2026"
context: "Evitar repetir intentos"
evidence: "Descargas de YouTube desde la nube devuelven 403; ACES oscurecía; voz elevenlabs_v3 no se parecía y deletreaba POV; check agota el tiempo en 3D pesado"
limitations: "La situación de YouTube puede cambiar"
results: "Cada uno tiene alternativa documentada"
updated: 2026-11-29
tags: [herramientas, youtube, voz, check]
summary: "YouTube 403 (usar grabaciones del usuario), ACES, elevenlabs_v3, check en 3D"
---

# Herramientas y caminos que no funcionaron

- Bajar videos de YouTube desde la nube: 403. No evadir la protección; pedir grabaciones de pantalla al usuario.
- `ACESFilmicToneMapping` + viñeta: oscuro para el usuario.
- Voz `elevenlabs_v3`: no se parecía y deletreaba "POV".
- `hyperframes check` en escenas 3D pesadas: "no progress for 120 s" → snapshots.
- `pkill -f` con un patrón que coincide con el propio comando mata la shell.
