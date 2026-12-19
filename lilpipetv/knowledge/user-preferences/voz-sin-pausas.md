---
id: voz-sin-pausas
title: "Su voz sin silencios, pero con cortes que suenen naturales"
type: preferencia
confidence: media
source: "Mensaje de Pipe del 2026-12-19 sobre out-d02e (Día 2)"
context: "Corte de la toma de Pipe a cámara leyendo el guion (iPhone), en los TikTok de la serie OUT!"
evidence: "Sobre el Día 2 v1 (cortes de 0,1 s y 1,3 s de respiración o ruido después de 'por 10'): 'necesito que quites los silencios, que mi voz suene inmediato al finalizar la oración'. Sobre v2, cortada de más: 'estoy hablando pausado, tiene que sonar los cortes de manera natural… lo estás haciendo muy mal, peor que antes'"
limitations: "Dos reacciones sobre el mismo video. Sin escucharlo, lo natural se juzga con medidas (bordes de cada tramo, pausas que quedan) y transcripción"
results: "out-d02e v2 (solo subir el umbral a -42 dB) partió frases en 7 lugares y sonó entrecortada. v3: se cortan solo pausas de 0,25 s o más y cada borde crece hasta -52 dB; 15 tramos, 24,6 s, ninguna pausa de 0,13 s o más"
updated: 2026-12-19
tags: [voz, corte, silencios, ritmo, out, tiktok]
summary: "Cortar solo las pausas reales (0,25 s o más) y las respiraciones, sin partir frases ni comerse bordes de palabra"
---

# Voz sin silencios, con cortes naturales

**Preferencia (Pipe, 19-12-2026):** cuando lee el guion habla pausado. Se le cortan los silencios para que cada frase entre en cuanto termina la anterior, pero los cortes tienen que sonar naturales: dentro de una frase no se corta.

## Cómo se hace

- El ruido del cuarto en sus tomas del iPhone está cerca de -54 dB. Las respiraciones y las risas suaves quedan entre -48 y -40 dB, así que un umbral de -48 dB las cuenta como voz.
- Se detecta la voz con -42 dB, pero **solo se cortan pausas de 0,25 s o más**. Un umbral alto, por sí solo, parte las frases en cada bajón corto y le quita trozos a las palabras: eso fue la v2 de out-d02e, "peor que antes".
- Cada tramo crece hacia afuera mientras siga por encima de -52 dB, hasta 0,12 s, para conservar las "s" suaves y los finales de palabra. Luego se agregan 0,02 s y el corte se redondea hacia afuera a fotogramas completos.
- Después del corte se revisa cada borde: la energía justo afuera del tramo debe quedar por debajo de -46 dB. Si queda por encima, se cortó una palabra.
- Hay que transcribir el resultado. Si Whisper escribe "¡Adiós!", "¡Suscríbete!" o "de la ciudad" en un tramo, ese tramo es ruido y va a SKIP.
- Los tiempos de las palabras cambian: hay que volver a transcribir y revisar que ningún texto de arriba baje de 3 s.
