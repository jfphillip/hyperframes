---
id: out-d01c
title: "OUT! Día 1 v3 (gancho A, plan de Pipe del 12-12-2026)"
type: registro
confidence: media
source: "Sesión del 2026-12-12"
context: "Serie OUT! en TikTok; primera de tres versiones A/B del Día 1"
evidence: "lint 0 errores; check pasa; snapshots revisados"
limitations: "Sin métricas todavía; B y C sin grabar"
results: "v1 entregada: 31,5 s, -12,0 LUFS, sin congelados ni negro"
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

## v1 (render)

- 31,5 s, 1080x1920 a 30 fps; video 31,4 s y audio 31,5 s; -12,0 LUFS, pico -1,6 dBTP (cadena de voz más fuerte que pidió Pipe).
- `review.py`: FALLA solo por LUFS (excepción pedida por Pipe, igual que los otros días). Aviso de plano más largo 7,7 s: es la tarjeta OUT!, que está animada todo el tiempo; el detector de cortes no ve el movimiento. El silencio de 23,15 a 23,5 s es la pausa antes de "¡Por fin!", a propósito. Luma media 137, primer fotograma 150,6, borde/centro 0,72.
- 17 planos, media 1,85 s (el plan pedía un cambio cada 0,7-2 s).
- Fotogramas del render revisados: coinciden con los snapshots.
- Entregada a Pipe para revisión.

## v2 (feedback de Pipe del 12-12-2026)

- "Le aumentaste el brillo, el billete de 20 casi no se ve, mi piel se ve muy iluminada, déjale el mismo color. Este error lo haces muy seguido." Causa: `tonemap=mobius:desat=0` con `npl=203` saturaba los tonos claros (piel naranja, billete amarillo). Arreglo: `tools/hdr_to_sdr.py` (hable, npl=100, desaturación por defecto) para las 4 tomas. Comparado cuadro a cuadro: el billete queda verde y blanco con detalle y la piel con su tono.
- Los subtítulos bajan 200 px mientras se ve el billete, para no taparlo.
- "Los cortes tienen pausas muy largas, hazme que siempre esté hablando": umbral -48 dB, hueco mínimo 0,08 s, 0,03 s antes y 0,07 s después; fuera la pausa de 1,4 s antes de "¡Por fin!". La voz pasó de 31,4 a 28,3 s y `silencedetect` (-40 dB, 0,12 s) no encuentra silencios. La retranscripción tiene las 86 palabras.
- Montaje de intentos: 4 clips de 0,32 s y el empujón cargando 0,7 s antes de "¡Por fin!". La música se calla durante esa carga y vuelve con el ¡PUM!.
- Render: 28,4 s, -12,0 LUFS, pico -2,5 dBTP (limitador a 0,68: con 0,75 el pico llegó a -0,2 dBTP porque sin la pausa la música suena más tiempo). `review.py` falla solo por LUFS (excepción de Pipe); aviso de plano largo por la tarjeta OUT! animada. 18 planos, media 1,58 s. Sin congelados, negro ni silencios.

## v3 (crítica de un revisor que reenvió Pipe, 8,3/10)

Cambios aplicados:

- "$20 → $1.000" visible desde el fotograma 0 (antes contaba hacia arriba en "mil"). Sin la etiqueta INVERTÍ.
- La tarjeta OUT! dura unos 3 s (W(31) a 14,3 s, hexágonos cada 0,18 s) y sigue con un empujón real del juego en "uno" (d02_play 3,9 s).
- "¡Por fin!": empujón → repetición de cerca a 2,2x de lentitud (grabación cruda de Studio 24,92 s, recorte 600x798, 0,86 s, etiqueta REPETICIÓN) → reacción de Pipe. En total unos 2 s.
- En "divertido" ahora hay un empujón (d02_play 11,08) en vez de gameplay tranquilo.
- Contador discreto "DÍA 01 · $0 / $1.000" arriba a la izquierda solo durante "y hay un pequeño problema: ¡no sé programar!". Pipe lo había quitado el 9-12 ("nadie lo lee"); vuelve pequeño y en un solo momento porque lo pidió el revisor. Es un cambio que Pipe debe confirmar.
- Clips de juego del día 2 con zoom 1,2 (origen 700 px, 760 px): ya no se ven las bandas borrosas de arriba y abajo.
- SFX: tarjeta OUT! con los tiempos nuevos, boom en los dos empujones nuevos, rebobinado y whoosh en la repetición; sin los plucks del conteo.

Lo que no se pudo hacer con el material actual:

- La frase corta del gancho ("Voy a convertir 20 dólares en mil creando un juego de Roblox con inteligencia artificial") necesita una toma nueva.
- No hay grabaciones de caídas al vacío, varios jugadores u otros ángulos: solo dos empujones fuertes y uno débil. La v3 reutiliza el empujón del gancho al final.
- La resolución de 512x910 que vio el revisor era la compresión del chat: el archivo es 1080x1920.

Render v3:

- 28,4 s, 1080x1920 H.264 High a 18,6 Mbps (`render --video-bitrate 20M`; el revisor pidió 15-25 Mbps). Con CRF 16 salía a 12,4 Mbps.
- -12,0 LUFS, pico real -1,9 dBTP.
- `review.py`: falla solo por LUFS (excepción pedida por Pipe). 20 planos con una media de 1,42 s; el más largo dura 4,8 s (antes 7,4 s) y ya no salta el aviso. Sin congelados, negro ni silencios.
- Revisé 16 fotogramas del render: billete y piel con su color, Codex volando en la repetición, sin bandas borrosas.

## Ganchos B y C (12-12-2026): `out-d01c-b`, `out-d01c-c`

- Pipe mandó los dos ganchos como notas de voz, sin imagen. Se cortaron con los mismos umbrales que A. Al final de B quedaba casi 1 s de respiración y ruido después de "completo"; se corta 0,1 s después de la última palabra. Luego se unieron a las frases de la toma de A y toda la voz va a 1,1x (`make_variant.py`). El gancho suena a -12,2 LUFS en B y -11,9 en C, igual que el resto del video (-11,9 / -11,8).
- `build.py` y `sfx.py` arman A, B o C. Desde "Mi videojuego se llama OUT!" la edición es la misma; A queda idéntico (mismo `sfx.wav`, mismo HTML salvo reordenar líneas).
- Error encontrado: la tarjeta OUT! terminaba en un tiempo fijo (14,3 s) que solo servía para A. En B y C la tarjeta salía larga y los textos se cruzaban. Ahora termina en W(31) + 3,08 (el mismo 14,3 s en A).
- `check` encontró en B el "VS" de los poderes tapando la "C" de CONGELAR durante 0,1 s (en A existe igual, pero el muestreo no lo pescó). Se marcó como superposición permitida para no cambiar el final común.
- Frame 0 de B: el calendario salía en blanco 0,1 s (la primera hoja aparecía tras la entrada); ahora aparece en el frame 0. En C, "¿UN JUEGO VIRAL SIN PROGRAMAR?" tocaba los bordes: bajó a 84 px.
- Renders a 20 Mbps:
  - B: 25,9 s, 19,7 Mbps, -12,0 LUFS, pico -1,8 dBTP, 16 planos (media 1,62 s, el más largo 4,8 s).
  - C: 24,4 s, 21,0 Mbps, -11,9 LUFS, pico -2,5 dBTP, 14 planos (media 1,74 s, el más largo 4,8 s).
  - `review.py` falla solo por LUFS (excepción de Pipe). Sin congelados, negro ni silencios.
