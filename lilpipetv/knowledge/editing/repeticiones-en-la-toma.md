---
id: repeticiones-en-la-toma
title: "Las frases repetidas en una toma se esconden en la transcripción"
type: observacion
confidence: media
source: "out-d01d, feedback de Pipe del 2026-12-14: 'la parte de Mi reto la repito dos veces'"
context: "Corte de voz a cámara por tramos (make_voice.py) y transcripción con whisper small"
evidence: "Pipe dijo 'Mi reto es ganar.' y luego 'Mi reto es ganar mil dólares'. Al transcribir el corte completo salió una sola frase con palabras estiradas (2 s para 'mi reto es ganar mil dólares'); al transcribir cada tramo por separado aparecieron las dos."
limitations: "Un caso; whisper small (el modelo medium no se puede bajar en este entorno)"
results: "Arreglado con SKIP en out-d01d/make_voice.py; voz de 24,0 a 22,9 s"
updated: 2026-12-14
tags: [edicion, voz, transcripcion, repeticiones, qa]
summary: "Antes de entregar, transcribir cada tramo de voz por separado y buscar arranques en falso; whisper pega las repeticiones en la transcripción completa"
---

# Las frases repetidas en una toma se esconden en la transcripción

- Pipe graba de corrido y a veces arranca una frase, se detiene y la vuelve a decir. Al cortar los silencios, las dos versiones quedan pegadas.
- Whisper, al transcribir el corte completo, junta la repetición en una sola frase. La señal es una frase con palabras demasiado lentas o estiradas.
- Qué hacer: transcribir cada tramo de voz (`cuts.json`) por separado y comparar con el guion. Un tramo que termina a media frase y otro que empieza con las mismas palabras es un arranque en falso: se quita el primero.
