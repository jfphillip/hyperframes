---
id: voz-sin-pausas
title: "Su voz sin silencios, pero con cortes que suenen naturales"
type: preferencia
confidence: media
source: "Mensaje de Pipe del 2026-12-19 sobre out-d02e (Día 2)"
context: "Corte de la toma de Pipe a cámara leyendo el guion (iPhone), en los TikTok de la serie OUT!"
evidence: "Sobre el Día 2 v1 (cortes de 0,1 s y 1,3 s de respiración o ruido después de 'por 10'): 'necesito que quites los silencios, que mi voz suene inmediato al finalizar la oración'. Sobre v2, cortada de más: 'estoy hablando pausado, tiene que sonar los cortes de manera natural… lo estás haciendo muy mal, peor que antes'"
limitations: "Cuatro reacciones sobre el mismo video. Sin escucharlo, se juzga con medidas: bordes de cada tramo, huecos entre palabras y sílabas por segundo contra su referencia"
results: "v2 (solo umbral -42 dB) partió frases y sonó entrecortada. v3 (solo pausas de 0,25 s o más, bordes hasta -52 dB) seguía sonando lenta: 'sigue igual'. Su referencia de 60 s va a 6,44 sílabas/s; v4 a 1,27x igualó ese ritmo, pero Pipe la rechazó: 'no me gusta la velocidad, déjalo en la velocidad normal'. v5: velocidad normal y Pipe regrabó la frase lenta ('Día 2…'), que pasó de 5,8 s a 4,1 s"
updated: 2026-12-19
tags: [voz, corte, silencios, ritmo, out, tiktok]
summary: "Cortar pausas y respiraciones sin partir frases, siempre a velocidad normal; si una frase suena lenta, la regraba él"
---

# Voz sin silencios, con cortes naturales

**Preferencia (Pipe, 19-12-2026):** cuando lee el guion habla pausado. Se le cortan los silencios para que cada frase entre en cuanto termina la anterior, pero los cortes tienen que sonar naturales: dentro de una frase no se corta.

## Cómo se hace

- El ruido del cuarto en sus tomas del iPhone está cerca de -54 dB. Las respiraciones y las risas suaves quedan entre -48 y -40 dB, así que un umbral de -48 dB las cuenta como voz.
- Se detecta la voz con -42 dB, pero **solo se cortan pausas de 0,25 s o más**. Un umbral alto, por sí solo, parte las frases en cada bajón corto y le quita trozos a las palabras: eso fue la v2 de out-d02e, "peor que antes".
- Cada tramo crece hacia afuera mientras siga por encima de -52 dB, hasta 0,12 s, para conservar las "s" suaves y los finales de palabra. Luego se agregan 0,02 s y el corte se redondea hacia afuera a fotogramas completos.
- Después del corte se revisa cada borde: la energía justo afuera del tramo debe quedar por debajo de -46 dB. Si queda por encima, se cortó una palabra.
- **Su voz va a velocidad normal (1,0x).** Cuando lee un guion habla más lento que cuando improvisa: su referencia (un video suyo de 60 s, cortado a su gusto) va a 6,4 sílabas por segundo y el Día 2 iba a 5,6. Acelerarlo a 1,27x igualó el ritmo, pero Pipe lo rechazó: "no me gusta la velocidad, déjalo en la velocidad normal". No se acelera.
- **Si una frase suena lenta, se le dice cuál y la regraba él.** En el Día 2 regrabó "Día 2 creando un videojuego…" en dos tomas iguales (IMG_7909 e IMG_7910). La frase pasó de 5,8 s a 4,1 s sin tocar la velocidad. La toma nueva reemplaza solo esa frase: se iguala el nivel de su voz con el de la toma vieja antes de normalizar, y todas las piezas se escalan a la misma resolución.
- Hay que transcribir el resultado. Si Whisper escribe "¡Adiós!", "¡Suscríbete!" o "de la ciudad" en un tramo, ese tramo es ruido y va a SKIP.
- Los tiempos de las palabras cambian: hay que volver a transcribir y revisar que ningún texto de arriba baje de 3 s.
