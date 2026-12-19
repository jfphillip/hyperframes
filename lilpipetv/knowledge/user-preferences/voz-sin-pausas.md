---
id: voz-sin-pausas
title: "Su voz sin silencios, pero con cortes que suenen naturales"
type: preferencia
confidence: media
source: "Mensaje de Pipe del 2026-12-19 sobre out-d02e (Día 2)"
context: "Corte de la toma de Pipe a cámara leyendo el guion (iPhone), en los TikTok de la serie OUT!"
evidence: "Sobre el Día 2 v1 (cortes de 0,1 s y 1,3 s de respiración o ruido después de 'por 10'): 'necesito que quites los silencios, que mi voz suene inmediato al finalizar la oración'. Sobre v2, cortada de más: 'estoy hablando pausado, tiene que sonar los cortes de manera natural… lo estás haciendo muy mal, peor que antes'"
limitations: "Tres reacciones sobre el mismo video. Sin escucharlo, se juzga con medidas: bordes de cada tramo, huecos entre palabras y sílabas por segundo contra su referencia"
results: "v2 (solo umbral -42 dB) partió frases y sonó entrecortada. v3 (solo pausas de 0,25 s o más, bordes hasta -52 dB) seguía sonando lenta: 'sigue igual'. Su referencia de 60 s va a 6,44 sílabas/s; v4 a 1,27x iguala ese ritmo"
updated: 2026-12-19
tags: [voz, corte, silencios, ritmo, out, tiktok]
summary: "Cortar pausas y respiraciones sin partir frases, y acelerar hasta unas 6,4 sílabas por segundo, el ritmo de su referencia"
---

# Voz sin silencios, con cortes naturales

**Preferencia (Pipe, 19-12-2026):** cuando lee el guion habla pausado. Se le cortan los silencios para que cada frase entre en cuanto termina la anterior, pero los cortes tienen que sonar naturales: dentro de una frase no se corta.

## Cómo se hace

- El ruido del cuarto en sus tomas del iPhone está cerca de -54 dB. Las respiraciones y las risas suaves quedan entre -48 y -40 dB, así que un umbral de -48 dB las cuenta como voz.
- Se detecta la voz con -42 dB, pero **solo se cortan pausas de 0,25 s o más**. Un umbral alto, por sí solo, parte las frases en cada bajón corto y le quita trozos a las palabras: eso fue la v2 de out-d02e, "peor que antes".
- Cada tramo crece hacia afuera mientras siga por encima de -52 dB, hasta 0,12 s, para conservar las "s" suaves y los finales de palabra. Luego se agregan 0,02 s y el corte se redondea hacia afuera a fotogramas completos.
- Después del corte se revisa cada borde: la energía justo afuera del tramo debe quedar por debajo de -46 dB. Si queda por encima, se cortó una palabra.
- **La velocidad importa tanto como los cortes.** Cuando lee un guion habla más lento que cuando improvisa. Su referencia (un video suyo de 60 s, cortado a su gusto) va a 6,4 sílabas por segundo, con huecos entre palabras de 0,12 s o menos. Hay que medir sílabas por segundo sobre la transcripción y ajustar la velocidad hasta acercarse a ese ritmo: el Día 2 pasó de 1,1x a 1,27x.
- Hay que transcribir el resultado. Si Whisper escribe "¡Adiós!", "¡Suscríbete!" o "de la ciudad" en un tramo, ese tramo es ruido y va a SKIP.
- Los tiempos de las palabras cambian: hay que volver a transcribir y revisar que ningún texto de arriba baje de 3 s.
