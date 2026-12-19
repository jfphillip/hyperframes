---
id: voz-sin-pausas
title: "Su voz sin pausas: la frase siguiente entra apenas termina la anterior"
type: preferencia
confidence: media
source: "Mensaje de Pipe del 2026-12-19 sobre out-d02e (Día 2)"
context: "Corte de la toma de Pipe a cámara leyendo el guion (iPhone), en los TikTok de la serie OUT!"
evidence: "Sobre el Día 2 con cortes de 0,1 s entre frases y 1,3 s de respiración o ruido suave dentro de '¡Nada mal!': 'Cuando leo el día 2 necesito que quites los silencios, que mi voz suene inmediato al finalizar la oración'"
limitations: "Una sola reacción. Un umbral de -42 dB puede comerse finales muy suaves de palabra; en out-d02e v2 la transcripción salió completa"
results: "out-d02e v2: umbral -42 dB (antes -48), 0,02 s antes y 0,04 s después de cada tramo (antes 0,03 y 0,07); la voz bajó de 26,5 s a 23,7 s y no quedó ninguna pausa de 0,08 s o más bajo -35 dB"
updated: 2026-12-19
tags: [voz, corte, silencios, ritmo, out, tiktok]
summary: "Sin silencios en la voz: cortar respiraciones y ruido suave y dejar unos 0,05 s entre frases"
---

# Voz sin pausas

**Preferencia (Pipe, 19-12-2026):** cuando lee el guion, cada frase entra en cuanto termina la anterior. No deben quedar silencios ni respiraciones largas.

## Cómo se hace

- El ruido del cuarto en sus tomas del iPhone está cerca de -54 dB. Las respiraciones y risas suaves quedan entre -48 y -40 dB, así que un umbral de -48 dB las deja pasar como si fueran voz.
- Umbral de -42 dB, con 0,02 s antes y 0,04 s después de cada tramo, a 1,1x. Así quedan unos 0,05 s entre frases.
- Después del corte, medir las pausas (`< -35 dB`, 0,08 s o más) y transcribir. Si Whisper escribe "¡Adiós!", "¡Suscríbete!" o "de la ciudad" en un tramo, ese tramo es ruido.
- Los tiempos de palabra cambian: hay que volver a transcribir y revisar que ningún texto de arriba baje de 3 s.
