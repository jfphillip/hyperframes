---
id: review-out-d02
title: "Revisión de out-d02 (OUT! Día 2, TikTok)"
type: registro
confidence: media
source: "Edición del 2026-12-09 con la toma del carro y 4 grabaciones de pantalla del PC que mandó Pipe"
context: "Serie OUT! en TikTok, segundo episodio; primer guion que pasó la rúbrica de guion con 100/100"
evidence: "Pendiente: el video aún no está publicado"
limitations: "Sin métricas todavía; solo se grabaron los intentos 1 y 5, los intentos 2-4 van sobre el código de Studio; 43,1 s, un poco sobre los 30-40 s de la rúbrica"
results: "v1 (43,1 s) con inicio e isla quietos; v2 con acercamiento de cámara; v3 (40,5 s) con el personaje caminando al inicio, poco texto arriba, sin cola muda y la tarjeta de OUT! en 2,5D con sonidos por eliminación"
updated: 2026-12-09
tags: [proyecto, tiktok, out, serie, carro, pantalla]
summary: "Día 2 de OUT!: la mecánica de empujar, cuántos intentos le tomó a la IA"
status: en-revision
format: carro
---

# Revisión de out-d02

## Qué es

Día 2 de "Día N creando un juego en Roblox con IA hasta ganar $1.000", solo TikTok. Guion en `serie-out/dia-02.md` (v3, 100/100 en `serie-out/rubrica-guion.md`).

## Cómo se hizo

- `media/aroll.mp4`: la toma del carro reducida con una EDL (`edl.json`, 14 tramos de la toma original) y luego sin pausas (envolvente RMS de 10 ms, umbral -48 dB). 26 piezas, 40,5 s, video y audio de igual duración.
- Pantallas del PC a vertical: el código con relleno gris oscuro (`pad` #181818), el juego con fondo borroso del mismo recorte. Se recortó la barra lateral de Claude (nombre y proyectos de Pipe) y `delogo` tapa el panel de personas de Roblox.
- `build.py` genera `index.html` con eventos anclados a palabras (`W(i)`, `@N`): isla con 8 jugadores y botón EMPUJAR tachado, tarjeta de OUT!, zoom a Codex, contador INTENTO 1→5 con ✗ y ✓, final "5 INTENTOS" sobre Codex que vuelve.
- Las islas hexagonales van en un solo SVG de polígonos: 38 `clip-path` disparaban la advertencia de capas pesadas (riesgo de captura negra).

## Notas de producción

- Empalmes revisados transcribiendo el resultado: se recuperó "se llame", se quitó un "Pruebas" suelto y el tartamudeo "al contrín… al contrincante".
- El cierre necesita ~0,5 s + 0,3 s por palabra (`line_unread`): cola de 2,6 s.
- El primer fotograma de cada clip de pantalla se eligió mirando snapshots: el juego en 0,3 s no mostraba personajes, el intento 1 en 0 s era solo cielo.

## Diferencias con el guion (dichas a Pipe)

- Solo hay grabación de los intentos 1 y 5; 2, 3 y 4 se cuentan sobre el código de Studio.
- Pipe dice "después de varios intentos"; la pantalla dice 5 (dato que dio Pipe).
- No hay clip de reacción.
- Dura 43,1 s (la rúbrica pide 30-40 s).

## v1 → v2 (2026-12-09)

- `review.py` sobre la v1: -11,8 LUFS (fuera de la puerta por pedido de Pipe, igual que el Día 1), congelados de 0,7 a 4,7 s (fotograma 0 quieto bajo el título) y de 9,7 a 11,3 s (isla quieta), plano más largo 9,2 s, 2,4 s de silencio en la cola.
- El clip del juego no sirve para dar movimiento al inicio: a los 4 s ya hay un "¡PUM!" que adelanta el pago. Arreglo en la v2: acercamiento lento de cámara (escala 1 → 1,14 en el fotograma 0, 1 → 1,1 en la isla).
- v2: `check` pasa, congelados ninguno, -11,8 LUFS, pico -2,4 dBTP, video 43,1 s. Quedan dos avisos: LUFS (pedido de Pipe) y plano más largo 9,2 s (23,2 → 32,4). Ese aviso es del detector: el prompt y el código de Codex son la misma pantalla oscura y el corte de 29,0 s no se detecta. Entregada.

## Feedback de Pipe sobre la v2 y v3 (2026-12-09)

- "Que se vea moviendo el personaje de Roblox": el inicio ya no es una foto con zoom. Es `d02_walk.mp4`, el personaje caminando hacia Codex (juego 0,2-3,85 s, antes del primer "¡PUM!" en 3,9 s), a 0,74x para cubrir los 4,9 s del título. La grabación cruda antes de 5,0 s no sirve: es OBS, cielo y la aparición del personaje.
- "Los últimos segundos córtalos si no tienen voz": sin cola. El video termina con la voz (40,5 s). Se fueron "5 INTENTOS", "Mañana, Día 3" y Codex que vuelve; el pago queda en INTENTO 5 ✓ y el empujón.
- "No pongas tanto texto arriba, nadie lo lee y se pierde el foco" y "solo en partes importantes y que duren al menos 3 segundos": fuera el contador de dinero y días y el zoom de 0,6 s al nombre de Codex. Arriba hay un solo texto a la vez: ¿CUÁNTOS INTENTOS? (4,7 s y 3,1 s) o INTENTO n (desde el primer intento, 7,5 s). El botón EMPUJAR y el logo de OUT! entran con su tarjeta para durar más de 3 s, y las tres líneas del título salen juntas.
- "Haz mejor la animación de OUT!, como en 3D, con sonidos cuando cada jugador se elimina, movimiento de las baldosas, más rápido, más acción": la tarjeta de OUT! se rehízo en 2,5D (`island25()` en `build.py`).
  - Hexágonos aplastados con un lado más oscuro, dibujados de atrás hacia adelante; un `<g>` SVG por baldosa (sin `clip-path`).
  - Las baldosas caen en ola desde el centro y los jugadores aterrizan.
  - El logo tiene relieve con sombras apiladas, entra de golpe y sacude la tarjeta.
  - 7 eliminaciones, una cada 0,18 s: destello, aplastón, el jugador sale volando con giro, la baldosa se pone roja y cae, la cámara se sacude.
  - El del centro gana: crece, su baldosa se pone dorada y le cae la corona.
  - Sonidos: whoosh, boom, pop que sube de tono más thwip por eliminación, sparkle y chime. Quedan unos 12 dB bajo la voz.
  - La isla subió (centro y = 880) para que los subtítulos (top 1200) no la tapen.
- v3: 40,5 s, video y audio iguales; -11,8 LUFS, pico -2,4 dBTP; sin congelados ni silencios.
  - Aviso de plano más largo (9,8 s, 23,2 → 33,0): son el prompt y el código, dos pantallas oscuras que el detector no separa.
  - `check` marca contraste bajo en el título sobre la caminata (1,4:1 y 2:1, el chequeo no cuenta el contorno negro) y en el botón gris, que es gris a propósito. En los fotogramas el título se lee por el contorno.
  - Entregada.
