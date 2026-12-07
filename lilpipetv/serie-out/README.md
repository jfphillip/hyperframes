# Serie OUT!: "Día N intentando ganar $1.000 con mi juego de Roblox (sin saber programar)"

## Datos fijos

|                      |                                                                                                                                            |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Juego                | **OUT!**, party game de empujones (8 jugadores, arena que se cae, último en pie gana)                                                      |
| Cómo se construye    | Claude Code + IA. Pipe no sabe programar: es parte del reto                                                                                |
| Día 1                | Primer día de programación (empieza de cero)                                                                                               |
| Lanzamiento          | **Sábado 2 de enero de 2027, 6:00 pm (Colombia)**, coincide con el evento x2 de los sábados                                                |
| Meta                 | **$1.000 USD antes del 31 de marzo de 2027**                                                                                               |
| Las cuentas          | 1.000 USD = 263.158 Robux ganados (DevEx 0,0038) ≈ 376.000 Robux gastados por jugadores. Primer cobro posible: 30.000 Robux = 114 USD      |
| Contador en pantalla | `DÍA N · $X / $1.000 · Lanzamiento en N días` (después del lanzamiento: `· N jugadores`)                                                   |
| Reglas del reto      | 1) Todo el código lo escribe la IA. 2) Se muestra cada dólar ganado y gastado. 3) Fecha límite 31 de marzo. 4) Si no llega, cuenta por qué |

## Cómo trabajamos cada día

Para cada día Claude entrega, siempre en este orden:

1. **Hook**: la imagen del primer segundo, el texto en pantalla y la primera frase.
2. **Guion para leer**: el texto completo, tal cual, para leerlo en el carro.
3. **Clips que necesito**: la lista con nombres de archivo (`D01_carro.mp4`, `D01_prompt.mp4`…).

Pipe graba y sube los archivos al chat con esos nombres; Claude edita (contador, subtítulos, zooms a la pantalla, gráficos del dinero, sonido) y entrega el Short y, en los hitos, el largo.

### Cómo grabar

- **Carro**: estacionado, nunca manejando. Micrófono de solapa (el motor y el aire arruinan la voz). Luz de ventana de frente. Celular a la altura de los ojos.
- **Mejor truco**: grabar el carro **horizontal en 4K** con la cara centrada. De una sola toma salen el Short vertical y el largo horizontal. Si el celular no graba 4K, grabar vertical para el Short.
- **Pantalla**: OBS (gratis) a 1080p o más, pantalla completa, sin cortar. Los errores y las esperas se graban también: Claude los acelera o los usa como momento gracioso.
- **Reacciones**: un segundo celular en el escritorio grabando la cara cuando pruebas algo. Las caras al ver un error o un acierto valen oro.
- Siempre 2 tomas del guion. Equivocarse no importa: Claude corta.

## Calendario de videos

| Fecha aprox. | Día | Short (diario) | Largo                                                                      |
| ------------ | --- | -------------- | -------------------------------------------------------------------------- |
| 7 dic        | 1   | Día 1          | Se graba la intro del largo #1 (el "antes")                                |
| 13 dic       | 7   | Día 7          | **#1 "Intenté crear un juego de Roblox sin saber programar (Día 1 al 7)"** |
| ~19 dic      | 13  | Día 13         | **#2 "Mis primeros jugadores reales probaron mi juego"**                   |
| 2 ene        | 27  | Lanzamiento    | **#3 "Lancé mi juego de Roblox… esto pasó"**                               |
| ~9 ene       | 34  |                | **#4 "Mi primera semana: ¿cuánto gané?"**                                  |
| cuando pase  |     |                | **#5 "Mi primer cobro de Roblox"** (30.000 Robux = $114)                   |
| 31 mar       |     |                | **#6 "¿Gané $1.000 con mi juego de Roblox?"**                              |

Por qué el primer largo es en el Día 7 y no en el Día 1: el Día 1 todavía no hay juego que mostrar. Los largos de "N días creando un juego" (14 días, 130 días) rinden porque tienen recorrido. La intro se graba el Día 1 porque el "antes" no se puede recrear después.

## Formatos virales para copiar (la estructura, no el contenido)

Vistas públicas de YouTube consultadas el 7-12-2026 (vistas brutas, no comparadas con la mediana de cada canal).

| Formato                           | Ejemplo que funcionó                                                                                  | Vistas         | Cómo lo usamos                                  |
| --------------------------------- | ----------------------------------------------------------------------------------------------------- | -------------- | ----------------------------------------------- |
| Honestidad que se ríe de sí mismo | JasperDev, "Hice un JUEGO en ROBLOX (y es muy cutre…)"                                                | 1,67 M         | "Mi juego después de 3 días (es horrible)"      |
| IA con límite de tiempo           | Donovish, "I Made a Game Using ChatGPT in 24 Hours"                                                   | 1,31 M         | "Le di 1 hora a la IA para hacer el mapa"       |
| 1 minuto vs 10 minutos vs 1 hora  | bubblx, "Roblox fighting game in 1 Minute VS 10 Minutes VS 1 Hour"                                    | 2,22 M         | "El empujón hecho en 1 minuto vs 1 hora"        |
| IA contra IA                      | Crazy Cat, "ChatGPT vs Gemini Make Steal An Egg"; NecroDev "4 IAs compiten"                           | 1,78 M; 660 K  | "Claude vs ChatGPT: ¿quién hace mejor el mapa?" |
| Número de dinero en el título     | Supdoggy, "Hice un juego de Roblox por $50,000"; TEG "My AI Roblox Game Made 10,000,000 Robux"        | 1,60 M; 1,18 M | El contador $X / $1.000 en cada título          |
| Proyecto por días                 | janisjanis01, "Hice un juego de Roblox en 130 días"; "Making a Viral Roblox Survival Game in 14 Days" | 532 K; 659 K   | La serie entera                                 |
| El fracaso como historia          | Duckable, "Mi juego viral de Roblox MURIÓ… así que hice uno mejor"                                    | 1,28 M         | Si un día sale mal, ese es el video             |
| Resultado primero                 | Patrón común en los Shorts: se ve el resultado y luego cómo se llegó                                  |                | Cada Short abre con lo que se logró ese día     |

No se copian títulos literales, guiones, música ni la identidad visual de esos canales.

## Cómo hacer el juego viral (lo que dice Roblox y lo que hicieron los éxitos)

- **Roblox recomienda por retención a 28 días y por engagement por jugador**, no por visitas totales. No se cuentan los jugadores que llegan por anuncios, redes o amigos para el ranking, pero sí entran al juego. Conclusión: los videos traen jugadores; lo que haga que vuelvan decide si Roblox lo empuja.
  - Partida en menos de 10 s desde que entras.
  - Algo nuevo cada día: recompensa diaria, racha, cosmético coleccionable.
  - Progreso que se lleva a la próxima sesión (nivel, estelas, coronas ganadas).
- **Eventos en vivo los fines de semana**: Grow a Garden y Steal a Brainrot subieron a ~15 M de jugadores simultáneos con eventos "Admin Abuse" de fin de semana, anunciados antes en TikTok, X y Discord.
  - Para OUT!: el sábado 6-8 pm, **Pipe entra en vivo como admin**: activa rondas locas, regala estelas, empuja a todos. Se anuncia en los Shorts de la semana y se graba: es contenido para la serie.
- **Momentos que se comparten solos**: la repetición en cámara lenta del KO y las traiciones ya están en el diseño; que sean fáciles de grabar (botón de clip o cámara de repetición).
- **Lo social**: el mayor gusto de los éxitos es fastidiar a otros jugadores (robar, empujar). OUT! ya lo tiene: el empujón es la mecánica.
- **Monetización sana para niños**: cosméticos y comodidades, nada de pagar para ganar; nada de cajas de premio con Robux.

Fuentes: [Roblox Discovery](https://create.roblox.com/docs/production/promotion/discovery), [Roblox Newsroom: optimizing discovery (2026)](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox), [GamesRadar: Grow a Garden](https://www.gamesradar.com/games/mmo/with-21-million-concurrent-players-roblox-hit-grow-a-garden-is-bigger-than-half-of-steam-combined-but-players-are-already-flooding-another-far-weirder-competitor), [Pocketgamer.biz: Steal a Brainrot 25 M](https://www.pocketgamer.biz/robloxs-steal-a-brainrot-becomes-first-game-to-surpass-25m-concurrent-players), [PC Gamer: Steal a Brainrot](https://www.pcgamer.com/games/sim/one-of-robloxs-biggest-experiences-right-now-is-a-bizarre-italian-brainrot-character-stealing-simulator-and-lord-help-me-i-now-understand-why-its-so-popular), [Roblox DevEx](https://create.roblox.com/docs/production/monetization/developer-exchange).
