---
id: out-d02e
title: "OUT! Día 2 'empujón ×1, ×10, ×100' (plan reenviado por Pipe el 19-12-2026)"
type: registro
confidence: media
source: "Sesión del 2026-12-19"
context: "Serie OUT! en TikTok; Día 2 después del Día 1 'destruir amistades' (out-d01d)"
evidence: "lint 0 errores; check pasa; snapshots y fotogramas del render revisados; voz verificada transcribiendo el corte; review.py falla solo por LUFS (excepción de Pipe)"
limitations: "Sin métricas todavía. Lo natural de la voz se juzgó con medidas y transcripción, sin escucharla. critique.py no se corrió"
results: "Entregado: 26,6 s, 20,7 Mbps, -12,0 LUFS, 16 planos"
updated: 2026-12-19
tags: [out, roblox, tiktok, dia2, escalada, empujon]
summary: "Día 2 con escalada ×1, ×10, ×100; v6 con el empujón del Día 1 como ×100 (Codex sale volando por arriba), la voz a velocidad normal y la frase Día 2 regrabada"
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

## v3 (19-12-2026): el ×100 bien mapeado y la voz natural

Pipe sobre v2: "Codex se va a volar lejos es ×100; ×10 es cuando lo empujo fuera; el normal solo unos pocos hexágonos. El momento más importante es el ×100… hice dos tomas, una desde atrás en tercera persona y otra de lado; la idea es poner las dos repitiendo… estoy hablando pausado, tiene que sonar los cortes de manera natural… lo estás haciendo muy mal, peor que antes".

- **Hecho: el mapeo estaba al revés.** El ×100 es la grabación de las 18:23, con dos tomas: de atrás (¡¡KABOOM!! 6,43) y de lado ("Hoy no me caigo. Lo juré.", ¡¡KABOOM!! ¡AAAAAAH! 13,07). En las dos Codex vuela lejos al cielo dando vueltas.
  - El ×10 es la de las 18:27: lo saca de la isla.
  - El error vino de suponer que "desaparece en un fotograma" era el más fuerte. Lección: cuál toma es cuál se le pregunta a Pipe antes de montar, no se deduce.
- **Hecho: la v2 cortaba mal.** Al subir el umbral a -42 dB sin más, partió frases continuas en 7 lugares y les quitó 0,03 s en medio de palabras ("Roblox", "bastante bien", "multiplicarla"…), con un fundido en cada lado.
  - v3 corta solo pausas de 0,25 s o más, cada borde crece hasta -52 dB y el corte se redondea hacia afuera.
  - Resultado: 15 tramos, ningún borde con voz afuera, ninguna pausa de 0,13 s o más, 24,6 s.
- **Montaje del ×100.**
  - La toma de atrás carga con acercamiento. El ¡¡KABOOM!! cae en "¿Pero qué hice?" y el zoom vuelve atrás para que el vuelo quepa. El texto de arriba se va para que no tape a Codex subiendo.
  - Después, la toma de lado lo repite: KABOOM, ¡AAAAAAH! y Codex se va.
  - Luego su reacción con la mano en la cabeza. Cierra con Pipe a cámara preguntando, con `¿LO DEJAMOS ASÍ?` arriba.
  - El gancho es la toma de lado cargando, cortada antes del KABOOM.
- **Se fue de esta versión:** "Vi a Dios. Me dijo que no." (Codex volviendo, del ×10) y la toma lateral del ×10, para que el ×100 tenga sus dos tomas y el final caiga en la pregunta.
- **Render v3.** 24,7 s, -12,0 LUFS, pico -2,5 dBTP, luminancia 130,3, 12 planos (el más largo 5,3 s: Pipe a cámara). Sin congelados, negro ni silencios.
  - `review.py` falla solo por LUFS (excepción de Pipe).
  - La tira de fotogramas está revisada. `critique.py` no se corrió.
- **Arreglado de paso:** en v2, `FUERZA ×1` y `FUERZA ×10` se encimaban 0,3 s.

## v4 (19-12-2026): el mapeo de Pipe y la voz al ritmo de su referencia

Pipe sobre v3: "Es al revés, el ×100 es ×10. El ×100 es cuando sale a volar fuera de la pantalla. Nunca lo pusiste… el Día 2 sigue igual, corta cada espacio, que no haya un solo segundo de silencio". Volvió a mandar 18:27 como "el ×100" y 18:23 como "el ×10" (los mismos archivos, byte a byte), las referencias del plan y un video suyo de 60 s cortado en otro chat.

- **Hecho: mapeo final.** ×10 = 18:23: Codex vuela lejos en arco. ×100 = 18:27, con tres intentos:
  - de atrás, a carga completa: ¡¡KABOOM!! 23,10, "¡Llamaré a mi abogado!", desaparece a los 24,15;
  - de lado: sale de la pantalla entre dos fotogramas a 60 fps (53,29);
  - de atrás, al 0 % (72,9).
  - La v1 tenía este mapeo, pero tapaba el momento con un destello blanco y lo mostraba 1,1 s. Para Pipe "nunca lo puse". Las v2 y v3 lo invirtieron.
- **Montaje según el plan.** Va así:
  - gancho de lado, cortado un fotograma antes de que salga;
  - ×10 de atrás (KABOOM, vuela en arco) y su "¡Nada mal!" de medio segundo;
  - ×100 de atrás, con acercamiento y la música abajo; el resultado completo sin cortar en "¿Pero qué hice?";
  - su reacción, la repetición breve de lado (sale de la pantalla) y su cara preguntando.
  - Sin destello.
- **Hecho: la voz no tenía huecos, era lenta.** Su referencia (60 s) va a 6,44 sílabas por segundo, con huecos de 0,12 s como máximo. El Día 2 v3 iba a 5,56 sílabas por segundo con huecos de 0,15 s como máximo.
  - Los huecos eran iguales. La diferencia es que lee este guion más lento y alarga las palabras.
  - v4: la voz a 1,27x (antes 1,1x) da 6,44 sílabas por segundo. El video queda en 21,3 s.
- **Render v4.** 21,4 s, -12,0 LUFS, pico -2,7 dBTP, luminancia 128,1, 13 planos (el más largo 4,6 s). En la voz cortada no queda ningún hueco de más de 0,09 s bajo -40 dB. Sin congelados, negro ni silencios.
  - `review.py` falla solo por LUFS (excepción de Pipe).
  - La tira de fotogramas está revisada. `critique.py` no se corrió.
- Textos de arriba: `FUERZA ×10` entra 0,4 s antes para durar 3 s. `FUERZA ×100` dura 4,0 s y `¿LO DEJAMOS ASÍ?` cubre los últimos 3,0 s.

## v5 (19-12-2026): el ×100 que se ve volando, velocidad normal y la frase "Día 2" regrabada

Pipe sobre v4: "Quedó bien, pero el empujón ×100 no se vio… parece como si no lo empujara… es la única parte que modificaría. Y no me gusta la velocidad, déjalo en la velocidad normal. Te mandaré una nueva toma del día 2". Para el ×100 eligió "la toma de 18 23".

- **Hecho: el ×100 de 18:27 no sirve.** Codex desaparece entre dos fotogramas sin verse volar. El ×100 pasa a ser la toma de lado de 18:23:
  - "¿Me extrañaron?", la carga, ¡¡KABOOM!! ¡AAAAAAH! (13,07) y sale volando dando vueltas;
  - la repetición es el mismo empujón a media velocidad.
  - El ×10 queda con la toma de atrás de 18:23 (vuela en arco).
  - Revisado en fotogramas: Codex se ve en el aire en el empujón y en la repetición.
- **Voz a 1,0x.**
- **Toma nueva de "Día 2".** Pipe mandó dos tomas (IMG_7909 e IMG_7910) de "Día 2 creando un videojuego para destruir amistades hasta ganar mil dólares".
  - Son casi iguales: 3,45 s de "Día" a "dólares", sin pausas internas.
  - Se usó IMG_7909: mira a la lente en todos los fotogramas y su voz va 0,5 dB más fuerte.
  - Reemplaza la frase vieja ("Esto es día 2, creando… 1.000 dólares", 5,8 s) con un solo tramo de 4,1 s.
  - Otra ropa y la tele de fondo con OUT!; sale a cámara de 3,9 a 8,0 s.
- Voz total 25,3 s. Los textos de arriba duran 3,0-5,9 s.
- **Render v5.** 25,4 s, -11,9 LUFS, pico -2,5 dBTP, luminancia 137,2, 12 planos (el más largo 4,3 s). Sin congelados, negro ni silencios.
  - `review.py` falla solo por LUFS (excepción de Pipe).
  - Uniones de la frase nueva con la toma vieja: huecos de 0,10-0,11 s; nivel -14,2 LUFS contra -14,4 de la toma vieja.
  - Tira de fotogramas revisada. `critique.py` no se corrió.

## v6 (19-12-2026): el ×100 es el empujón del Día 1

Pipe: "¿Puedes poner el empujón del primer video del día 1, el que sale a volar Codex? Como si fuera el ×100".

- **Hecho: material.** Es la grabación cruda de Studio del Día 1 (2026-12-08_22-33-08, la misma de la que salió el plano lento del Día 1):
  - "Vi a Dios. Me dijo que no.";
  - carga del 2 % (14,45) al 83 %;
  - ¡PUM! "¡Llamaré a mi abogado!" a los 16,004;
  - Codex sale derecho hacia arriba y desaparece por el borde a los 16,45.
- **×100.**
  - 3,02 s a velocidad normal hasta el ¡PUM!, que cae en "¿Pero qué hice?".
  - Después, el vuelo a 0,4x.
  - El acercamiento llega a 1,2x y en el ¡PUM! vuelve a 1,0x, para que el vuelo quepa.
  - `FUERZA ×100` se esconde mientras Codex pasa por arriba (de GONE+0,25 a su reacción). En v5 lo tapaba al final.
- **Repetición.** El mismo empujón, más cerrado (recorte de 360 px), a 0,35x.
- **Gancho.** La carga de ese mismo empujón, cortada antes del ¡PUM!, para que el gancho prometa el mismo ×100.
- **Render v6.** 25,4 s, -11,9 LUFS, pico -2,6 dBTP, 13 planos (el más largo 4,3 s). `review.py` falla solo por LUFS. Los fotogramas del vuelo están revisados: Codex se ve subiendo hasta salir por arriba.

- **Pipe aprobó v6 (19-12-2026): "Está listo".**

## Pendiente

- Métricas a las 24 y 48 h.
