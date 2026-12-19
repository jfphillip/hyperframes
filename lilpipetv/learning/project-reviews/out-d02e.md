---
id: out-d02e
title: "OUT! Día 2 'empujón ×1, ×10, ×100' (plan reenviado por Pipe el 19-12-2026)"
type: registro
confidence: media
source: "Sesión del 2026-12-19"
context: "Serie OUT! en TikTok; Día 2 después del Día 1 'destruir amistades' (out-d01d)"
evidence: "lint 0 errores; check pasa; snapshots y fotogramas del render revisados; voz verificada transcribiendo el corte; review.py falla solo por LUFS (excepción de Pipe)"
limitations: "Sin métricas todavía. Qué grabación es ×10 y cuál ×100 se dedujo del orden de grabación y del texto del juego; falta que Pipe lo confirme. critique.py no se corrió"
results: "Entregado: 26,6 s, 20,7 Mbps, -12,0 LUFS, 16 planos"
updated: 2026-12-19
tags: [out, roblox, tiktok, dia2, escalada, empujon]
summary: "Día 2 con escalada ×1, ×10, ×100: gancho con el ×100 cortado antes del resultado; v2 sin pausas en la voz y el ×100 desde atrás"
---

# out-d02e: Día 2 "empujón ×1, ×10, ×100"

## Hecho (19-12-2026)

- Escalada progresiva del plan de Pipe: ×1 (¡PUM!, Codex vuela un poco), ×10 (¡¡KABOOM!!, sale disparado hacia arriba) y ×100 (desaparece en un fotograma). Texto de arriba: `EMPUJÓN ×100`, `FUERZA ×1`, `×10`, `×100` y `¿LO DEJAMOS ASÍ?`, uno a la vez y 3 s o más cada uno.
- Voz: la toma IMG_7878 es una exportación SDR del iPhone y no se convirtió. Se cortó por tramos a 1,1x, 26,5 s. Cada tramo se transcribió por separado: hubo un arranque en falso ("Esto es día 2 creando un juego en Roblox") y Whisper inventó texto ("de la ciudad", "¡Adiós!") en tramos de ruido de -54 dB. Se quitó "Coméntame ya mismo" para terminar en la pregunta.
- Juego: grabaciones de toda la ventana de Studio. La vista del juego es 1368x773, así que cada clip es un recorte 9:16 de toda su altura (431x766), escalado a 1080x1920 sin franjas (`make_clips.py`).
- Gancho: el ángulo lateral del ×100 cargando a ¡MÁXIMO!, cortado 0,04 s antes de que Codex desaparezca. El pago es el mismo plano: se ve desaparecer con un destello blanco y la música cortada 0,6 s antes.
- Final: Codex vuelve con "Vi a Dios. Me dijo que no.". El texto de arriba sale antes para que se lea ese globo.
- Render: 26,6 s, 20,7 Mbps, -12,0 LUFS, pico -2,5 dBTP, 16 planos (el más largo 5,4 s: Pipe a cámara). Sin congelados, negro ni silencios. `review.py` falla solo por LUFS (excepción de Pipe).

## v2 (19-12-2026): sin pausas y el ×100 desde atrás

Pidió dos cosas: "quita los silencios, que mi voz suene inmediato al finalizar la oración" y "pongamos la otra toma de ×100 que se ve de atrás, que se vea que lo mandé a volar lejos".

- **Voz.** Umbral de -42 dB (antes -48), con 0,02 s antes y 0,04 s después de cada tramo. Salió de 26,5 s a 23,7 s.
  - Se fueron 1,3 s de ruido suave después de "por 10" y una cola después de "¿Pero qué hice?". Whisper escribió "¡Adiós!" y "¡Suscríbete!" en esos tramos, así que eran ruido.
  - No queda ninguna pausa de 0,08 s o más bajo -35 dB.
  - Se volvió a transcribir y se separaron dos palabras pegadas ("100.¿Pero", "amigos.¿Lo") en el inicio de su tramo.
- **×100.** El plano de lado se cambió por la toma de atrás de la grabación de las 18:27: carga, ¡MÁXIMO! y ¡¡KABOOM!! (crudo 23,10) en "¿Pero qué hice?", con acercamiento y sacudida.
  - Observación: en esa toma Codex sale disparado justo detrás del personaje de Pipe. Se ven el KABOOM y la burbuja "¡Llamaré a mi abogado!" hasta que desaparece (crudo 24,15), pero no una trayectoria larga.
  - La toma de atrás donde Codex sí vuela lejos y dando vueltas es la de las 18:23, que se usa como ×10 y en el cierre. Si Pipe quería esa, el mapeo ×10/×100 está al revés.
- **Ritmo.** Sin pausas, se quitó la repetición lenta del ×10. Los textos de arriba se reajustaron para seguir en 3 s o más: `×10` entra 0,3 s antes y `¿LO DEJAMOS ASÍ?` dura 3,0 s.

- **Render v2.** 23,8 s, -11,9 LUFS, pico -2,7 dBTP, luminancia 132,9, 15 planos (el más largo 5,1 s). Sin congelados, negro ni silencios.
  - `review.py` falla solo por LUFS (excepción de Pipe).
  - La tira de fotogramas del render está revisada. `critique.py` no se corrió.

## Pendiente

- Que Pipe confirme que la toma de atrás de las 18:27 era la que quería. Si quería la de las 18:23, invertir ×10 y ×100.
- Métricas a las 24 y 48 h.
