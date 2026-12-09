# Día 2 (TikTok, ~45 s): el empujón

Ayer el video cerró con "mañana toca lo más importante: crear la habilidad principal, que es empujar". Hoy se cumple esa promesa.

Grabar al final del día, después de la sesión con Claude Code, para contar lo que pasó de verdad. Donde hay opciones entre corchetes, leer solo la que pasó y poner los números reales (intentos, lo que hizo el muñeco).

Contador: `DÍA 2 · -$20 / $1.000 · SALE EN 23 DÍAS` (si se publica el 10 de diciembre; si es otro día, lo ajusto en la edición).

Versión 2 del guion (9-12-2026), reescrita después de calificar la primera con la skill `yt-script`: la pregunta del día ahora se abre en el segundo 4 y no en el 17, el resumen para nuevos va después de la pregunta y el cierre tiene un solo pedido. Detalle en "Calificación" al final.

## Gancho

- **Segundo 0**: tu personaje frente a un muñeco en la isla, todavía sin empujar (la pregunta: ¿se va a mover?).
- **Texto en pantalla** debajo del contador: `¿LA IA HACE EL EMPUJÓN?`
- **Primeras frases**: el título fijo y enseguida "En mi juego no puedes ganar si no puedes empujar, y a 23 días de lanzarlo, todavía nadie puede. Hoy lo intenta Claude."

## Guion para leer

Léelo como si se lo contaras a un amigo, sin prisa. Unas 130 palabras, unos 45 segundos ya editado. Lo que salga distinto y sea verdad, déjalo: en el Día 1 lo improvisado ("contando la suscripción de Claude") funcionó mejor que lo leído.

> Día dos creando un juego en Roblox con inteligencia artificial hasta ganar mil dólares.
>
> En mi juego no puedes ganar si no puedes empujar, y a 23 días de lanzarlo, todavía nadie puede. Hoy lo intenta Claude.
>
> Si es la primera vez que me ves: yo no sé programar. Mi juego se llama OUT!: ocho jugadores en una isla que se cae a pedazos, y gana el último en pie. Todo el código lo escribe Claude, una inteligencia artificial.
>
> Le escribí esto: [lee tu pedido tal cual lo escribiste].
>
> Le pedí un muñeco para probarlo, apreté la tecla, y…
>
> [SI FUNCIONÓ A LA PRIMERA] …salió volando de la isla. A la primera.
> [SI TOMÓ VARIOS INTENTOS] …[lo que pasó en el primero: salió volando hasta el cielo / me empujé yo mismo / no se movió]. Le conté a Claude qué pasó, y en el intento número [N]… salió volando de la isla.
> [SI NO FUNCIONÓ HOY] …[lo que pasó]. Lo intenté [N] veces y todavía no funciona.
>
> [SI FUNCIONÓ] Ya existe lo más importante del juego. Mañana: que la isla se vaya cayendo.
> [SI NO FUNCIONÓ] Mañana sigo, porque sin esto no hay juego.
>
> Ayúdenme con algo: ¿con qué tecla empujo, E, F o clic? Comenten. La más votada se queda en el juego.

## Qué se ve mientras hablas

| Tiempo  | Frase                                         | Se ve                                                                      |
| ------- | --------------------------------------------- | -------------------------------------------------------------------------- |
| 0-4 s   | Título                                        | `D02_play`: tu personaje frente al muñeco, quieto; contador y texto arriba |
| 4-10 s  | "En mi juego no puedes ganar…"                | Tarjeta: 8 jugadores quietos en la isla, nadie se mueve (la hago yo)       |
| 10-20 s | "Si es la primera vez que me ves…"            | Tú en el carro y la tarjeta de OUT! del Día 1 (la reutilizo)               |
| 20-25 s | "Le escribí esto…"                            | `D02_prompt`: tu pedido escribiéndose, con zoom al texto                   |
| 25-28 s | "Le pedí un muñeco… apreté la tecla, y…"      | `D02_play` a pantalla completa                                             |
| 28-36 s | El resultado (y los intentos, si hubo varios) | `D02_play` en el momento exacto y `D02_reaccion` justo en esa palabra      |
| 36-45 s | Lo de mañana y la votación                    | Tú en el carro; aparecen las tres opciones E / F / CLIC en pantalla        |

## Clips que necesito

| Archivo            | Qué grabar                                                                                                                      | Duración    |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| `D02_carro.mp4`    | Tú en el carro leyendo el guion, **vertical**, 2 tomas seguidas. Estacionado, micrófono de solapa como el Día 1                 | 2-3 min     |
| `D02_prompt.mp4`   | Pantalla: escribes el pedido del empujón en Claude Code y esperas la respuesta completa, sin cortar                             | lo que dure |
| `D02_play.mp4`     | Pantalla: le das Play y empujas al muñeco **varias veces**, con los intentos que fallen o salgan raros                          | 1-3 min     |
| `D02_reaccion.mp4` | Tu cara (segundo celular en el escritorio) la primera vez que empujas. Funcionó muy bien en el Día 1: es el plano que más se ve | lo que dure |

Para probar el empujón no necesitas otra persona: pídele a Claude "pon un muñeco (dummy) en la isla para probar el empujón". Si lo grabas con OBS en vez de filmar el monitor con el celular, la pantalla se ve más nítida en TikTok.

## Empaque

- **Texto del post**: `Día 2 creando un juego en Roblox con IA hasta ganar $1.000. Hoy le pedí a la IA lo más importante: empujar 💥`
- **Hashtags**: `#roblox #robloxstudio #gamedev #inteligenciaartificial #claudeai`
- **Comentario fijado**: `Vota aquí: ¿E, F o clic para empujar? 👇 La más votada queda en el juego. (Comenta TESTER si quieres jugar antes que nadie)`

En el video se pide una sola cosa (votar la tecla); TESTER queda solo en el comentario fijado. Si usas la tecla ganadora, cuéntalo en el Día 3 ("ganó la E"): quien votó vuelve a ver si ganó.

## Calificación (9-12-2026)

Con la skill `yt-script` (los primeros 15 s tienen que confirmar el título, abrir una pregunta y prometer que hay respuesta) y su medidor `hookscore.py`. El medidor está hecho para inglés: se calificó una traducción fiel de la frase que va después del título, que es lo que cambia entre versiones. Es una guía, no una promesa: su propia nota dice que separa ganchos malos de buenos, pero casi no distingue los éxitos de un creador de sus fracasos.

| Gancho (frase después del título)                                                                                                | Nota   |
| -------------------------------------------------------------------------------------------------------------------------------- | ------ |
| v1: "Si es la primera vez que me ves: no sé programar. Mi juego se llama OUT!…"                                                  | 35     |
| "Hoy le pedí a la IA lo más importante de mi juego: empujar. Sin eso, mi juego no existe."                                       | 28     |
| "Sin empujón, mi juego son ocho personas paradas en una isla. Hoy la IA tiene que arreglar eso."                                 | 37     |
| "Faltan 23 días para lanzar mi juego y todavía no se puede lo único que importa: empujar."                                       | 51     |
| **v2: "En mi juego no puedes ganar si no puedes empujar, y a 23 días de lanzarlo, todavía nadie puede. Hoy lo intenta Claude."** | **66** |

Qué falló en la v1 y cómo se arregló:

1. **La pregunta del día llegaba en el segundo 17.** Antes iban 40 palabras de resumen; es la zona donde más gente se va. Ahora se abre en el segundo 4 y el resumen va después, cuando ya hay una razón para quedarse.
2. **El gancho hablaba de Pipe, no del espectador.** "No puedes ganar" le habla a quien juega; "23 días" y "nadie puede" ponen plazo y problema.
3. **Faltaban números reales.** Ahora el guion pide el número de intentos y qué hizo el muñeco; si hubo varios intentos, eso abre una segunda pregunta a mitad del video sin inventar nada.
4. **12 segundos de cola después del pago y dos pedidos** (dólares, mañana, TESTER). El dinero ya está en el contador; queda lo de mañana y un solo pedido, la votación.
5. Se mantiene lo que ya estaba bien: pago visual (el muñeco volando y tu cara), historia que se entiende sin ver el Día 1 y nada inventado.
