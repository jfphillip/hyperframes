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
summary: "Día 2 con escalada ×1, ×10, ×100: gancho con el ×100 cortado antes del resultado, Codex desaparece en un fotograma, vuelve con Vi a Dios"
---

# out-d02e: Día 2 "empujón ×1, ×10, ×100"

## Hecho (19-12-2026)

- Escalada progresiva del plan de Pipe: ×1 (¡PUM!, Codex vuela un poco), ×10 (¡¡KABOOM!!, sale disparado hacia arriba) y ×100 (desaparece en un fotograma). Texto de arriba: `EMPUJÓN ×100`, `FUERZA ×1`, `×10`, `×100` y `¿LO DEJAMOS ASÍ?`, uno a la vez y 3 s o más cada uno.
- Voz: la toma IMG_7878 es una exportación SDR del iPhone y no se convirtió. Se cortó por tramos a 1,1x, 26,5 s. Cada tramo se transcribió por separado: hubo un arranque en falso ("Esto es día 2 creando un juego en Roblox") y Whisper inventó texto ("de la ciudad", "¡Adiós!") en tramos de ruido de -54 dB. Se quitó "Coméntame ya mismo" para terminar en la pregunta.
- Juego: grabaciones de toda la ventana de Studio. La vista del juego es 1368x773, así que cada clip es un recorte 9:16 de toda su altura (431x766), escalado a 1080x1920 sin franjas (`make_clips.py`).
- Gancho: el ángulo lateral del ×100 cargando a ¡MÁXIMO!, cortado 0,04 s antes de que Codex desaparezca. El pago es el mismo plano: se ve desaparecer con un destello blanco y la música cortada 0,6 s antes.
- Final: Codex vuelve con "Vi a Dios. Me dijo que no.". El texto de arriba sale antes para que se lea ese globo.
- Render: 26,6 s, 20,7 Mbps, -12,0 LUFS, pico -2,5 dBTP, 16 planos (el más largo 5,4 s: Pipe a cámara). Sin congelados, negro ni silencios. `review.py` falla solo por LUFS (excepción de Pipe).

## Pendiente

- Confirmar con Pipe cuál grabación es ×10 y cuál ×100.
- Métricas a las 24 y 48 h.
