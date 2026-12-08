---
id: review-out-d01
title: "Revisión de out-d01 (OUT! Día 1, TikTok)"
type: registro
confidence: media
source: "Edición del 2026-12-08 con los clips que mandó Pipe (carro, pantalla del celular, Studio, plataforma, reacción, audio de WhatsApp)"
context: "Serie OUT! en TikTok, primer episodio; primer video de la serie con Pipe a cámara"
evidence: "Pendiente: el video aún no está publicado"
limitations: "Sin métricas todavía; la voz va a -11,8 LUFS, fuera de la puerta de -14 ±1,5, por pedido de Pipe"
results: 'v1 (80 s) rechazada: pausas largas, voz desfasada de los labios, frase de $0 sobrante. v2 (67,8 s) sin silencios, audio y video de igual duración. v4 (59,4 s) sin frases redundantes, cara en "funcionó", sale en 24 días'
updated: 2026-12-08
tags: [proyecto, tiktok, out, serie, carro]
summary: "Día 1 de OUT!: quién es, qué juego hace, con qué IA, la meta y la primera plataforma"
status: en-revision
format: carro
---

# Revisión de out-d01

## Qué es

Día 1 de "Día N creando un juego en Roblox con IA hasta ganar $1.000", solo TikTok.

## Cómo se hizo

- `media/aroll.mp4`: la toma del carro (3:39) sin pausas ni repeticiones, con el audio de WhatsApp ("Y ahí está… o yo") en su lugar. Cortes por silencio (RMS por 0,25 s) y verificados transcribiendo el resultado con whisper `small --language es`.
- `build.py` genera `index.html`: contador arriba, título, subtítulos por frases, clips de pantalla, tarjeta animada de OUT!, fechas y el contador de dinero que pasa de $0 a -$20.
- Los videos (`media/`, `renders/`) no van a git.

## Notas de producción

- Whisper alarga las palabras en tomas con pausas largas: transcribir la versión sin pausas da tiempos fiables.
- `ffmpeg` con 26 trims en un solo filtro se quedó sin memoria; cortar pieza por pieza y unir con concat sí funciona.
- Lo genuino de la toma (pagó la suscripción de $20, "lo hizo Claude… o yo") funciona mejor que el guion leído: se dejó.

## Feedback de Pipe sobre la v1 (2026-12-08)

- "Las pausas están muy largas, mi voz tiene que estar siempre sonando": cada silencio entre palabras se recorta a menos de 0,2 s (umbral -48 dB, 0,12 s de margen después de cada palabra para no comerse las "s" finales).
- "Subtítulos y voz desfasados de los labios": causa real, cada pieza de video se redondeaba a cuadros y el audio no; con 25 piezas la voz quedó ~0,4 s corrida. Arreglo: cada pieza dura un número entero de cuadros y el audio se corta a esa misma duración (`atrim` + `apad`). Comprobado: video y audio del render miden 67,80 s.
- "Hoy llevo cero dólares" sobraba: queda solo "hoy llevo menos 20 dólares".
- Los eventos de `build.py` ahora se anclan a palabras (`W(i)`), no a segundos fijos: si cambia el corte, todo se mueve solo.

## v3 (2026-12-08): más volumen en la voz

- Pipe pidió subirle un poco a su voz. Sobre el render v2 se rehízo solo el audio (video copiado, sin volver a renderizar): compresor suave, `loudnorm` a -11,6 y limitador después de remuestrear a 48 kHz. Resultado: -11,8 LUFS (antes -14,4), pico -2,4 dBFS.
- Queda fuera de la puerta `lufs_integrated` (-14 ±1,5) por pedido del usuario. Si los próximos días piden lo mismo, es candidato a cambiar la puerta para esta serie (con `/lp-evolve`).
- Poner el limitador antes de remuestrear dejó picos en 0 dBFS: va después de `aresample`.

## v4 (2026-12-08): más corto, sin redundancias

Pedido de Pipe: quitar el "hoy hoy" del segundo 41, "un juego que la gente juegue, disfrute, se haga viral", "en español lo que quiero hacer", el final "o bueno, lo hizo Claude… o yo", poner la cara justo en "y funcionó", acortar y cambiar el contador a "sale en 24 días" porque publica el 9 de diciembre.

- Cortes nuevos sobre la toma original: el tramo de "hoy" empieza en 148,50 (después del "ho-" suelto); se quitó también "con una habilidad" (106,72 → 107,84), que repetía lo que explica la tarjeta. Queda "Empujas a los demás para sacarlos del ring".
- Resultado: 59,4 s (antes 67,8), 33 piezas, video y audio de 59,40 s. Pasa la puerta de 60 s.
- Los anclajes `W(i)` y `@N` se reasignaron alineando el texto viejo con el nuevo (`difflib`), sin poner segundos a mano.
- Reacción: en `reaccion.mp4` la boca se abre a los 1,4 s (no 1,25 como se anotó antes; comprobado con una tira de fotogramas). El clip se coloca para que ese instante caiga en el inicio de "funcionó"; la plataforma pasa después, con "Y ahí está… en mi vida".
- Orden de los planos al final: pedido → cara → plataforma. La cara antes de la plataforma se lee como causa y efecto.
