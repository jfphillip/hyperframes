# Día 3: 1 minuto vs 10 minutos vs 1 hora (la isla que se cae)

**Versión 2 (10-12-2026), 100/100 en `serie-out/rubrica-guion.md`.** Pipe pidió otro Día 3: el Día 1 y el Día 2 no se hicieron virales. La versión 1 quedó en `dia-03-v1.md`.

## Por qué cambia (hipótesis, sin métricas todavía)

No tengo los números de TikTok de los dos videos (vistas, tiempo promedio visto, porcentaje que lo vio completo). Con dos videos no se puede sacar una regla. Lo que sí tienen en común los dos, comparado con lo que funciona en el nicho:

1. **Los primeros 5 s son el título de la serie, no un gancho.** "Día N creando un juego…" no le dice nada a quien no conoce la serie. En el Día 2 la pregunta hablada llegó a los 13,5 s. En la investigación del nicho (`knowledge/competitor-analysis/series-dev-roblox-2026-12.md`) los "Día 1 creando mi juego" sin apuesta tienen muy pocas vistas. La regla de retención dice que no haya más de 2 s de contexto antes del conflicto.
2. **Para entender el video hay que seguir la serie.** En Para Ti casi nadie te conoce. El video tiene que funcionar solo.
3. **Mucho carro y mucho código.** A quien juega Roblox le interesa el juego. En el Día 2 el juego en movimiento llegaba tarde.
4. **Usamos poco el formato con más evidencia.** "1 minuto vs 10 minutos vs 1 hora" tiene 2,22 M de vistas en el nicho (`knowledge/viral-patterns/formatos-serie-dev-roblox.md`), y lo estábamos guardando para más adelante.

Lo que cambia en este video:

- Abre con el gancho, no con el título.
- Se entiende sin haber visto los días anteriores.
- Casi todo es juego.

**Esto cambia una regla de la serie (el título fijo hablado al inicio), así que necesita tu OK.** El "Día 3" sigue en la voz, en una frase después del gancho, y en el texto del post.

## La idea

Le das a Claude **una sola tarea**: que la isla se caiga a pedazos. Mides el tiempo y pruebas el juego en tres momentos:

1. Al **1 minuto** paras a Claude (tecla Esc), le das Play y grabas lo que haya. Si no hizo nada, también vale.
2. Le dices "sigue" y a los **10 minutos** vuelves a probar.
3. Sigues hasta **1 hora** y haces la prueba final, con Codex encima de la isla.

No hay que deshacer nada: es la misma isla con 1, 10 y 60 minutos de trabajo. Cada prueba muestra lo que salió de verdad.

## Gancho

- **Fotograma 0**: la prueba del 1 minuto, en movimiento: tu personaje en la isla y lo que haya pasado (o no pasado).
- **Texto arriba**, el único: `1 MIN VS 1 HORA`. En cada prueba, la etiqueta cambia abajo: `1 MINUTO`, `10 MINUTOS`, `1 HORA`.
- **Primera frase, en el segundo 0**: "Le di a una IA un minuto, diez minutos y una hora para que mi isla se caiga a pedazos."

## Guion para leer

Unas 70 palabras, unos 30-35 segundos ya editado. Los corchetes se llenan con lo que pasó de verdad. Si te sale distinto y es verdad, déjalo así.

> Le di a una IA un minuto, diez minutos y una hora para que mi isla se caiga a pedazos.
>
> Un minuto: [lo que pasó de verdad].
>
> Es el día tres de mi reto: no sé programar, todo lo hace Claude, y mi juego de Roblox, OUT!, sale el 2 de enero y tiene que ganar mil dólares.
>
> Diez minutos: [lo que pasó].
>
> Una hora: [lo que pasó]…
>
> [Tu frase final, corta, lo que de verdad piensas al verlo.]

El video termina en tu última frase, sobre la isla de 1 hora cayéndose con Codex encima. No hay segundos mudos ni pedido hablado.

## Qué se ve mientras hablas

El juego se ve desde el fotograma 0. El carro solo aparece en la frase del reto, y máximo 2 s seguidos.

| Tiempo  | Frase                    | Se ve                                                                                         |
| ------- | ------------------------ | --------------------------------------------------------------------------------------------- |
| 0-4 s   | El gancho                | `D03_1min`: la isla de 1 minuto; arriba `1 MIN VS 1 HORA`, abajo `1 MINUTO` con un reloj      |
| 4-7 s   | "Un minuto: …"           | `D03_1min`: lo que pasó, con zoom si es pequeño                                               |
| 7-13 s  | "Es el día tres…"        | Tú en el carro 2 s, después la tarjeta de OUT! en 3D del Día 2                                |
| 13-19 s | "Diez minutos: …"        | `D03_10min`: la prueba; el reloj salta a `10 MINUTOS`                                         |
| 19-31 s | "Una hora: …" y tu frase | `D03_1hora`: la isla cayéndose con Codex encima; el reloj salta a `1 HORA`; su globo de texto |

El loop: termina con la isla de 1 hora hecha pedazos. El fotograma 0 es la de 1 minuto, entera. El que repite el video ve otra vez la diferencia.

## Clips que necesito

| Archivo            | Qué grabar                                                                                                       | Duración    |
| ------------------ | ---------------------------------------------------------------------------------------------------------------- | ----------- |
| `D03_carro.mp4`    | Tú en el carro leyendo el guion ya con lo que pasó, **vertical**, 2 tomas. Estacionado, micrófono de solapa      | 1 min       |
| `D03_prompt.mp4`   | Pantalla (OBS): el pedido en Claude Code, el reloj del celular junto al monitor o en la pantalla, y cada "sigue" | lo que dure |
| `D03_1min.mp4`     | Pantalla (OBS), solo la ventana del juego: la prueba del minuto 1, desde el Play                                 | 20-30 s     |
| `D03_10min.mp4`    | Igual, la prueba del minuto 10                                                                                   | 20-30 s     |
| `D03_1hora.mp4`    | Igual, la prueba final con Codex en la isla hasta que todo se cae                                                | 30-60 s     |
| `D03_reaccion.mp4` | Opcional: tu cara (segundo celular) cuando le das Play a la prueba de 1 hora                                     | lo que dure |

Qué pedirle a Claude:

- **El pedido, una sola vez y siempre el mismo**: "Haz que la isla de OUT! se caiga a pedazos: que las baldosas tiemblen y se caigan una por una hasta que no quede nada."
- **Después de los 10 minutos**: "Pon a Codex en la isla, que se caiga con las baldosas y diga algo cuando se caiga." Las frases de Codex en el Día 2 ("¡Mi nariz!", "Vi a Dios. Me dijo que no", "Volví. Y estoy MUY enojado") las escribió la IA y son de lo más gracioso que tenemos.

Al grabar:

- Pon un cronómetro cuando mandes el pedido. Los tiempos tienen que ser de verdad.
- Activa el audio del escritorio en OBS: el Día 2 llegó sin el sonido del juego.
- Graba solo la ventana del juego, para que no salga la barra de Claude con tu nombre.

## Empaque

- **Título** (portada o primera línea): `La IA hizo mi isla en 1 minuto vs 10 minutos vs 1 hora | Juego de Roblox con IA`
- **Descripción**: `Día 3 creando un juego en Roblox con IA hasta ganar $1.000 🎮 Le di a Claude 1 minuto, 10 minutos y 1 hora para que la isla de mi juego OUT! se cayera a pedazos. No sé programar. ¿Cuál te gustó más? 👇`
- **Hashtags**: `#roblox #robloxstudio #gamedev #inteligenciaartificial #claudeai`
- **Comentario fijado**: `¿1 minuto, 10 minutos o 1 hora? 👇 (y comenta TESTER si quieres jugar antes que nadie)`

## Calificación (10-12-2026)

Con `serie-out/rubrica-guion.md`. El criterio 2 dice "justo después del título fijo". Aquí no hay título fijo al inicio: la pregunta va en el segundo 0. Si Pipe no aprueba quitar el título del inicio, el criterio se mide como antes y este guion no llega a 100.

| #   | Criterio             | Nota | Por qué                                                                                                                 |
| --- | -------------------- | ---- | ----------------------------------------------------------------------------------------------------------------------- |
| 1   | Fotograma 0          | 10   | La isla de 1 minuto en movimiento con `1 MIN VS 1 HORA` (4 palabras); se entiende sin sonido                            |
| 2   | Pregunta hablada     | 10   | La primera frase, en el segundo 0: abre "¿cómo queda con una hora?", sin título delante                                 |
| 3   | Pregunta no obvia    | 10   | Nadie sabe qué hace una IA en 1 minuto; la de 1 hora se ve al final                                                     |
| 4   | Pago visual al final | 10   | La isla de 1 hora cayéndose con Codex encima es lo último que se ve                                                     |
| 5   | Escalada             | 10   | Cada prueba es un bloque nuevo y más grande; lo que pasa a los 10 minutos abre la segunda pregunta ("¿y con una hora?") |
| 6   | Contexto para nuevos | 10   | Una sola frase, después del primer resultado                                                                            |
| 7   | Las 4 cosas          | 10   | Quién (no sabe programar), qué (OUT!, Claude), para qué ($1.000, 2 de enero), dónde va (día 3), todo en una frase       |
| 8   | Genuino y en su voz  | 10   | Los tiempos son reales y cada resultado es un espacio para llenar; frases cortas                                        |
| 9   | Cierre               | 10   | Termina en tu frase sobre el pago; sin pedido hablado; la isla destruida lleva a la entera del fotograma 0              |
| 10  | Duración             | 10   | ~70 palabras, 30-35 s                                                                                                   |
|     | **Total**            | 100  |                                                                                                                         |

**Medidor de ganchos** (`hookscore.py`, traducción fiel al inglés): los cuatro ganchos que probé quedan entre 34 y 40, incluido el de la versión 1. El medidor premia palabras en inglés y su propia nota dice que casi no distingue éxitos de fracasos de un mismo creador. Aquí decide la evidencia del formato (2,22 M en el nicho), no el medidor.

| Gancho                                                                                           | Nota |
| ------------------------------------------------------------------------------------------------ | ---- |
| Versión 1: título fijo + "¿Cuántos segundos crees que aguanto en mi propia isla?"                | 40   |
| "Le di a una IA un minuto para que mi isla se caiga. Después diez minutos. Después una hora."    | 36   |
| "Mi muñeco de pruebas me odia: la IA le dio personalidad y ahora lo tengo que tirar de una isla" | 36   |
| **"Le di a una IA un minuto, diez minutos y una hora para que mi isla se caiga a pedazos."**     | 34   |

Ganchos con la skill `ganchos-pregunta` (1 a 10 por fuerza de la pregunta y qué tan visual es el pago):

| Gancho                                | Tipo  | Nota | Por qué                                                                                  |
| ------------------------------------- | ----- | ---- | ---------------------------------------------------------------------------------------- |
| **1 minuto vs 10 minutos vs 1 hora**  | 2 y 4 | 9    | Se entiende sin conocer la serie; tres pagos visuales, el más grande al final            |
| Mi muñeco de pruebas me odia          | 1     | 8    | Codex es el personaje más gracioso que tenemos; mejor como hilo dentro de los videos     |
| ¿Cuántos segundos aguanto en mi isla? | 4     | 7    | Bajó de 9: depende de que el espectador ya quiera a Pipe, y casi nadie lo conoce todavía |
