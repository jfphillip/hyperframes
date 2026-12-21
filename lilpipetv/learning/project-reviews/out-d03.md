---
id: out-d03
title: "OUT! Día 3 'el poder más injusto: congelar + megaempujón' (plan reenviado por Pipe el 21-12-2026)"
type: registro
confidence: media
source: "Sesión del 2026-12-21"
context: "Serie OUT! en TikTok; Día 3 después del Día 2 'empujón ×1, ×10, ×100' (out-d02e v6, publicado)"
evidence: "lint 0 errores; check pasa; snapshots revisados; tramos de voz transcritos uno por uno; review.py falla solo por LUFS (excepción de Pipe)"
limitations: "Sin métricas del Día 1 ni del Día 2 en capturas. Primera vez con la regla de menos texto y efectos, cuyos valores (56 px, y 1150, música a 0,4) son una propuesta. critique.py no se corrió"
results: "v1: 24,5 s, -12,0 LUFS, pico -2,4 dBTP, 10 planos (el más largo 5,3 s)"
updated: 2026-12-21
tags: [out, roblox, tiktok, dia3, congelar, empujon]
summary: "Día 3: congelar a Codex y combinarlo con el megaempujón; primera edición con subtítulos pequeños, sin texto arriba y la música al frente"
---

# out-d03: Día 3 "congelar + megaempujón"

## v1 (21-12-2026)

- **Voz (IMG_7955).** La toma tiene 65,8 s con repeticiones. Se transcribió cada tramo por separado.
  - Gancho: la segunda versión, la completa.
  - Fuera: el arranque en falso "le pedí a mi", un ruido (Whisper oye "¡Suscríbete!"), el segundo "Creo que mis amigos…" (el primero es más rápido) y "nos vemos en el próximo video".
  - Queda "a mis amigos… o enemigos" (el chiste) y termina en "Déjalo en los comentarios", que sirve para la votación del plan.
  - 24,4 s a velocidad normal.
- **Montaje (Pipe: "los dos intentos puedes usarlos como videos de apoyo, sé creativo").**
  - Gancho: B con ¡CONGELADO! y "B-b-b-brrrr…", cortado antes del ¡PUM!.
  - "Ayer creamos el megaempujón": el ×100 del Día 2.
  - "Le pedí a la IA": el código de CONGELAR.
  - "permitiera congelar": B se congela.
  - "y se me ocurrió combinar… ¡Mira esto!": A en un solo plano, con el ¡¡KABOOM!! 0,4 s después de "esto".
  - "Creo que mis amigos…": la explosión de hielo de A a 0,35x y luego la de B a 0,5x.
  - Cierre a cámara.
- **Hecho (de la grabación):** en los dos intentos el bloque desaparece entre dos fotogramas a 60 fps. No se ve a Codex volando: el momento lo cuentan los pedazos de hielo, la estela, la cámara lenta, la sacudida y el sonido.
- **Estilo nuevo.** Subtítulos de 56 px en y 1150 (antes 78 px en y 1220). Sin texto arriba. Una sola sacudida. Música a 0,4: -25 LUFS, 11 LU bajo la voz (en el Día 2 era unos 19 LU).
- **Render v1.** 24,5 s, -12,0 LUFS, pico -2,4 dBTP, luminancia 124,7, 10 planos. Sin congelados, negro ni silencios. `review.py` falla solo por LUFS.

## Pendiente

- Que Pipe vea v1, sobre todo el tamaño y la altura de los subtítulos y el volumen de la música.
- Capturas de YouTube Studio del Día 1 y del Día 2 (Vista general e Interacción) para `/lp-analytics`.
