---
id: out-d01c
title: "OUT! Día 1 v3 (gancho A, plan de Pipe del 12-12-2026)"
type: registro
confidence: media
source: "Sesión del 2026-12-12"
context: "Serie OUT! en TikTok; primera de tres versiones A/B del Día 1"
evidence: "lint 0 errores; check pasa; snapshots revisados"
limitations: "Sin métricas todavía; B y C sin grabar"
results: "Pendiente de render y revisión"
updated: 2026-12-12
tags: [out, roblox, tiktok, dia1, ab, gancho]
summary: "Día 1 rehecho con el storyboard de Pipe: acción en el fotograma 0, $20 → $1.000, calendario, OUT!, fracaso, 5 intentos, ¡POR FIN!, votación de poderes"
---

# OUT! Día 1 v3

## Decisiones

- Voz de IMG_7769 cortada por tramos de voz (umbral -52 dB: el micrófono de mano sonaba más bajo que el del carro) y a 1,1x: 34,5 s → 31,4 s, cerca de los 28-30 s del plan. Video y voz se aceleran juntos, así que la boca sigue en sincronía.
- Se conservó una pausa de 1,4 s antes de "¡Por fin!", como pide el plan; ahí el empujón se ve cargando y la música se calla.
- Fotograma 0: el empujón de Codex del Día 2 en cámara lenta (1,6x) con la imagen temblando. Es el único clip donde alguien sale disparado de la isla.
- Texto arriba: un elemento a la vez y cada uno 3 s o más, salvo el calendario (2,1 s, es una tarjeta). "NO SÉ PROGRAMAR" y "¡POR FIN!" van en el subtítulo, grande y en color, para no sumar otro texto.
- Logo de la IA: se usó medio segundo del celular con Claude Code, la pantalla real, en vez de un logo.
- Los poderes empiezan en "dejar de jugarlo" para que estén 2,7 s en pantalla al final (el check pedía 2 s para el último texto).

## Errores y arreglos

- La flecha "→" no existe en Montserrat (salía "\_"): se dibujó en SVG.
- "2027" chocaba con los subtítulos: el calendario subió 60 px.
- `transcribe` escribe `transcript.json` en la carpeta del audio, no en la carpeta desde donde se corre: transcribir un segmento en la misma carpeta pisó la transcripción completa. Cada segmento va en su propia carpeta.
- El modelo `medium` de whisper no baja (host de descarga bloqueado); se usa `small`.
