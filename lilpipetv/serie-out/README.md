# Serie OUT! (solo TikTok, solo videos cortos)

"Día N intentando ganar $1.000 con mi juego de Roblox (sin saber programar)".

**Objetivo de la serie: vistas, atención y viralidad.** Monetizar en TikTok no importa. Los $1.000 son la meta del juego y la tensión de la historia, no la meta del canal.

## Datos fijos

|                      |                                                                                                                                            |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Plataforma           | **Solo TikTok, solo cortos.** Vertical 1080x1920. En este proyecto no se hacen videos largos                                               |
| Duración             | **20-35 s** por episodio (máximo 45 s; la regla del sistema es máximo 60 s)                                                                |
| Juego                | **OUT!**, party game de empujones: 8 jugadores, arena que se cae a pedazos, el último en pie gana                                          |
| Cómo se construye    | Claude Code + IA. Pipe no sabe programar: es el reto                                                                                       |
| Lanzamiento          | **Sábado 2 de enero de 2027, 6:00 pm (Colombia)**                                                                                          |
| Meta del juego       | **$1.000 USD antes del 31 de marzo de 2027** (≈ 376.000 Robux gastados por jugadores; ver `knowledge/platform-strategies/roblox-devex.md`) |
| Contador en pantalla | `DÍA N · $X / $1.000` arriba, siempre igual. Antes del lanzamiento añade `· sale en N días`; después, `· N jugadores`                      |
| Reglas del reto      | 1) Todo el código lo escribe la IA. 2) Se muestra cada dólar. 3) La fecha no se mueve. 4) Si sale mal, se cuenta                           |

## La historia de la serie

Una serie diaria funciona cuando cada episodio cierra una pregunta pequeña y deja abierta la grande. Tres preguntas grandes, una por acto:

| Acto            | Días                        | Pregunta grande                                             | Qué la mantiene viva                                         |
| --------------- | --------------------------- | ----------------------------------------------------------- | ------------------------------------------------------------ |
| 1. Construcción | Día 1 al 26 (7 dic - 1 ene) | ¿Alguien que no sabe programar puede hacer un juego con IA? | Cada día una pieza nueva que puede fallar, y la cuenta atrás |
| 2. Lanzamiento  | Sábado 2 de enero           | ¿Alguien lo va a jugar?                                     | Los seguidores probadores, el evento en vivo                 |
| 3. La meta      | 3 ene - 31 mar              | ¿Llega a $1.000?                                            | El número real cada semana, los retos con seguidores         |

Los personajes que se repiten:

- **Pipe**: el que no sabe y lo intenta igual. Se ríe de sus errores. El público lo acompaña porque puede fallar.
- **La IA**: el compañero raro que a veces lo salva y a veces lo arruina. Sus errores son los mejores momentos.
- **Los seguidores**: los probadores ("comenta TESTER") y los rivales. Entran a la historia y la empujan.
- **El reloj**: el contador. Sube la presión sin decir nada.

### Esqueleto de cada episodio (20-35 s)

Regla de historia: entre escena y escena va **"pero"** o **"por eso"**, nunca "y luego". Así cada parte causa la siguiente.

| Tiempo     | Parte                   | Qué pasa                                                                                         |
| ---------- | ----------------------- | ------------------------------------------------------------------------------------------------ |
| 0-2 s      | **Gancho**              | Una pregunta que se ve: la pantalla, el error o el reto. Texto en pantalla de 6 palabras o menos |
| 2-5 s      | Contexto                | Una sola línea con el contador: "Día 4. No sé programar. Cero dólares."                          |
| 5-15 s     | El intento              | Lo que le pidió a la IA hoy, con su frase textual                                                |
| 15-22 s    | **Pero…**               | El problema. Abre una pregunta nueva antes de que la primera se canse: "pero espera…"            |
| 22-30 s    | **Por eso…** y pago     | Lo que hizo. El pago es **visual**: le da Play y se ve si funciona                               |
| último 2 s | Gancho de mañana + loop | La frase de mañana conecta con la primera del video para que se repita                           |

Lo que no se hace:

- Abrir con el resultado ("esto es lo que logré"): responde la pregunta en el segundo 0 y ya no hay por qué quedarse.
- Contar el pago con palabras: si funcionó, se ve.
- Inventar fracasos o éxitos. Si el día fue aburrido, el episodio es corto y el gancho es la pregunta de mañana.

## Banco de ganchos calificados

Hechos con el marco de "ganchos de pregunta": un buen gancho crea una pregunta que el espectador no se estaba haciendo, y la respuesta llega al final y se ve. Tipos: 1 desenlace (¿qué pasa?), 2 transformación (¿cómo queda?), 3 reto (¿lo logra?), 4 medida o tiempo (¿cuánto?). Nota de 1 a 10 por fuerza de la pregunta y qué tan visual es el pago.

Salen de: la descripción de OUT!, el prompt de contenido que pasaste (retos, POV, "si me sacas te regalo", "1 contra 7", "solo con dash"), los formatos que ya funcionaron en el nicho (`knowledge/viral-patterns/formatos-serie-dev-roblox.md`) y la conversación de la serie.

| #   | Gancho (lo que dice Pipe)                                       | Tipo | Segundo 0                                    | Texto en pantalla        | Nota  | Cuándo                                                  |
| --- | --------------------------------------------------------------- | ---- | -------------------------------------------- | ------------------------ | ----- | ------------------------------------------------------- |
| 1   | "No sé programar. ¿Una IA me puede hacer un juego de Roblox?"   | 3    | Studio vacío y el prompt escribiéndose       | ¿LA IA LO PUEDE HACER?   | **9** | **Día 1 (ganador)**                                     |
| 2   | "El empujón hecho en 1 minuto, en 10 minutos y en 1 hora"       | 4    | Cronómetro en 1:00 y el empujón cutre        | 1 MIN VS 1 HORA          | 9     | Cuando ya exista el empujón (~Día 4-6)                  |
| 3   | "Si me sacas de la arena, te regalo…"                           | 1    | Pipe en el borde, 7 jugadores rodeándolo     | SI ME SACAS, TE REGALO…  | 9     | Primera prueba con seguidores y después del lanzamiento |
| 4   | "1 contra 7. ¿Cuánto aguanto?"                                  | 4    | Pipe solo en el centro, cronómetro corriendo | 1 CONTRA 7               | 9     | Con jugadores reales                                    |
| 5   | "Le pedí a una IA un juego de Roblox… y esto me dio"            | 2    | Pipe leyendo la respuesta, el juego tapado   | LE PEDÍ UN JUEGO A LA IA | 8     | Alternativa del Día 1                                   |
| 6   | "Claude contra ChatGPT: ¿quién hace mejor el mapa?"             | 3    | Dos pantallas lado a lado, mismo pedido      | CLAUDE VS CHATGPT        | 8     | Día de mapas (~Día 10-14)                               |
| 7   | "¿Mis seguidores pueden romper mi juego?"                       | 3    | El servidor llenándose de nombres            | ¿LO PUEDEN ROMPER?       | 8     | Día de probadores (comenta TESTER)                      |
| 8   | "¿Cuánto gané hoy con mi juego de Roblox?"                      | 4    | El panel de ventas tapado                    | ¿CUÁNTO GANÉ HOY?        | 8     | Solo después del lanzamiento                            |
| 9   | "La IA rompió mi juego… y faltan N días"                        | 2    | El juego roto, en rojo                       | FALTAN N DÍAS            | 8     | **Solo si pasa de verdad**                              |
| 10  | "Tengo 26 días para hacer un juego de Roblox. No sé programar." | 4    | Studio vacío y el contador 26                | 26 DÍAS · 0 CÓDIGO       | 7     | Video fijado del perfil                                 |
| 11  | "Le di 1 hora a la IA para hacer el mapa"                       | 4    | Cronómetro en 60:00                          | 1 HORA PARA EL MAPA      | 7     | Día de mapas                                            |
| 12  | "¿Se puede ganar solo con el dash?"                             | 3    | Pipe sin empujón, solo dash                  | SOLO CON DASH            | 7     | Con jugadores reales                                    |
| 13  | "Le escribí 'hazlo más divertido'… y esto pasó"                 | 2    | El prompt de 3 palabras                      | "HAZLO MÁS DIVERTIDO"    | 7     | Cuando agregue la ronda loca                            |
| 14  | "8 jugadores. Solo uno queda en pie."                           | 1    | La arena llena empezando a caerse            | SOLO 1 QUEDA             | 7     | Clips de juego para vender OUT!                         |
| 15  | "POV: tu mejor amigo te traiciona en OUT!"                      | 1    | Dos jugadores juntos en el borde             | POV: TU AMIGO            | 7     | Clips de juego para vender OUT!                         |
| 16  | "¿Qué tan malo puede ser un juego hecho en 3 días?"             | 2    | Pipe tapando la pantalla con la mano         | 3 DÍAS. ¿QUÉ TAN MALO?   | 6     | Día 3 si el juego está feo                              |
| 17  | "Para ganar mil dólares necesito 376 mil Robux"                 | 4    | El número gigante                            | 376.000 ROBUX            | 5     | Solo como frase del medio                               |
| 18  | "Esto es lo que logré hacer hoy en Roblox… y no sé programar"   | 2    | El resultado del día                         | DÍA 1                    | 4     | No como gancho: sirve de cierre                         |

Por qué ganó el #1: la pregunta ("¿la IA puede?") nace de la imagen, cualquiera la entiende en un segundo y la respuesta solo llega cuando le da Play al final. El #18, que era el gancho anterior del Día 1, baja a 4 porque muestra el resultado primero.

Los #3, #4, #12, #14 y #15 hacen dos trabajos: suben vistas y le muestran el juego a quien lo puede jugar. Necesitan jugadores reales, así que llegan desde la primera prueba con seguidores.

## Calendario aproximado

Se ajusta a lo que pase de verdad cada día. Un episodio por día, a la misma hora.

| Fecha      | Día   | Episodio clave                                                        | Gancho                    |
| ---------- | ----- | --------------------------------------------------------------------- | ------------------------- |
| 7 dic      | 1     | ¿La IA me puede hacer un juego?                                       | #1                        |
| ~9-12 dic  | 3-6   | El empujón: 1 min vs 10 min vs 1 hora                                 | #2                        |
| ~14-17 dic | 8-11  | Primera prueba con seguidores (los que comentaron TESTER)             | #7, #3                    |
| ~18-21 dic | 12-15 | Mapas: Claude contra ChatGPT, o 1 hora para el mapa                   | #6, #11                   |
| ~22-30 dic | 16-24 | Ronda loca, corona, repetición del KO; la crisis si llega             | #13, #9                   |
| 1 ene      | 26    | "Mañana sale mi juego": invitación al evento                          | #10                       |
| 2 ene      | 27    | Lanzamiento en vivo, sábado 6 pm                                      | #7                        |
| 3 ene      | 28    | ¿Cuánto gané el primer día?                                           | #8                        |
| desde ene  |       | Un "¿cuánto gané?" por semana + retos con seguidores + clips de juego | #3, #4, #8, #12, #14, #15 |

## Cómo trabajamos cada día

Claude entrega, siempre en este orden:

1. **Gancho**: segundo 0, texto en pantalla y primera frase.
2. **Guion para leer**: el texto completo, tal cual, para leerlo en el carro.
3. **Clips que necesito**: la lista con nombres de archivo (`D01_carro.mp4`, `D01_prompt.mp4`…).
4. **Empaque**: texto del post, hashtags y comentario fijado.

Pipe graba y sube los archivos al chat con esos nombres; Claude edita (contador, subtítulos, zooms a la pantalla, sonido) y entrega el video.

### Cómo grabar

- **Carro, vertical**: estacionado, nunca manejando. Celular **vertical** a la altura de los ojos. Micrófono de solapa (el motor y el aire arruinan la voz). Luz de ventana de frente. 2 tomas del guion; equivocarse no importa.
- **Pantalla**: OBS (gratis) a 1080p o más, sin cortar. Los errores y las esperas también se graban.
- **Reacciones**: un segundo celular en el escritorio grabando tu cara cuando le das Play.

### Cómo se arma el video

- Desde el segundo 0 se ve **la pantalla** (la pregunta visual). La cara del carro va abajo de la pantalla o entra en el segundo 2. Un plano de carro solo no dura más de 3 s seguidos.
- Subtítulos grandes quemados en el video, palabra por palabra.
- **Zona segura de TikTok**: nada importante a menos de 108 px arriba, 320 px abajo, 60 px a la izquierda ni 120 px a la derecha (botones de like, comentarios, texto del post). Son medidas de guías de terceros, TikTok no publica unas oficiales: se revisa en un celular antes de subir.

## Tácticas de TikTok para vistas

Lo que dice TikTok (hecho): el feed Para Ti ordena videos por la probabilidad de que la persona interactúe (vistas, me gusta, compartidos, comentarios, seguir), usa la información del video (texto, sonidos, hashtags), tiene en cuenta el feedback negativo, separa videos parecidos seguidos y no recomienda contenido duplicado.

Lo que hacemos con eso (hipótesis hasta tener números propios):

- **Comentarios como parte de la historia**: cada episodio pide algo concreto ("comenta TESTER", "¿funciona o no?", "¿qué le agrego mañana?"). Los mejores comentarios se responden **con un video**: es el episodio del día siguiente o uno extra.
- **Comentario fijado** con una apuesta: "¿Llego a los $1.000? Sí o no".
- **Serie fácil de seguir**: `DÍA N` en el primer fotograma y en el texto del post. Si TikTok te muestra la opción de listas de reproducción, una lista "OUT!" con todos los días.
- **Cortos**: 20-35 s. Lo corto se termina y se repite más; se mide en la analítica de TikTok antes de convertirlo en regla.
- **Cada video es nuevo**: el contador cambia cada día, nunca se resube el mismo video.
- **3-5 hashtags**: `#roblox #robloxstudio #gamedev #inteligenciaartificial #out`.
- Tono para todo público. Nunca prometer Robux gratis.

## Formatos virales para copiar (la estructura, no el contenido)

Vistas públicas de YouTube consultadas el 7-12-2026 (los mismos formatos se usan en TikTok). Vistas brutas, no comparadas con la mediana de cada canal.

| Formato                           | Ejemplo que funcionó                                                                                  | Vistas         | Gancho del banco |
| --------------------------------- | ----------------------------------------------------------------------------------------------------- | -------------- | ---------------- |
| 1 minuto vs 10 minutos vs 1 hora  | bubblx, "Roblox fighting game in 1 Minute VS 10 Minutes VS 1 Hour"                                    | 2,22 M         | #2               |
| IA contra IA                      | Crazy Cat, "ChatGPT vs Gemini Make Steal An Egg"; NecroDev "4 IAs compiten"                           | 1,78 M; 660 K  | #6               |
| Honestidad que se ríe de sí mismo | JasperDev, "Hice un JUEGO en ROBLOX (y es muy cutre…)"                                                | 1,67 M         | #16              |
| Número de dinero en el título     | Supdoggy, "Hice un juego de Roblox por $50,000"; TEG "My AI Roblox Game Made 10,000,000 Robux"        | 1,60 M; 1,18 M | contador, #8     |
| IA con límite de tiempo           | Donovish, "I Made a Game Using ChatGPT in 24 Hours"                                                   | 1,31 M         | #11              |
| El fracaso como historia          | Duckable, "Mi juego viral de Roblox MURIÓ… así que hice uno mejor"                                    | 1,28 M         | #9               |
| Proyecto por días                 | janisjanis01, "Hice un juego de Roblox en 130 días"; "Making a Viral Roblox Survival Game in 14 Days" | 532 K; 659 K   | la serie entera  |

No se copian títulos literales, guiones, música ni la identidad visual de esos canales.

## Cómo hacer el juego viral

- **Roblox recomienda por retención a 28 días y por engagement por jugador**, no por visitas totales. Los jugadores que llegan desde TikTok no cuentan para ese ranking, pero sí juegan: los videos traen gente, y lo que haga que vuelva decide si Roblox lo empuja.
  - Partida en menos de 10 s desde que entras.
  - Algo nuevo cada día: recompensa diaria, racha, cosmético coleccionable.
  - Progreso que se lleva a la próxima sesión (nivel, estelas, coronas).
- **Eventos en vivo los fines de semana**: Grow a Garden y Steal a Brainrot subieron a ~15 M de jugadores simultáneos con eventos de fin de semana anunciados antes en TikTok, X y Discord. Para OUT!: el sábado 6-8 pm Pipe entra como admin (activa rondas locas, regala estelas). Se anuncia en los videos de la semana y se graba: es contenido.
- **Momentos que se comparten solos**: la repetición en cámara lenta del KO y las traiciones. Que sean fáciles de grabar.
- **Lo social**: fastidiar a otros jugadores es el gusto de los éxitos. En OUT! el empujón es la mecánica.
- **Monetización sana para niños**: cosméticos y comodidades, nada de pagar para ganar.

Fuentes: [TikTok Transparency Center: sistema de recomendación](https://www.tiktok.com/transparency/recommendation-system/), [TikTok Newsroom: cómo recomienda videos](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/), [Ignite Social Media: zonas seguras](https://www.ignitesocialmedia.com/content-creation/what-are-the-safe-zones-for-tiktoks-and-instagram-reels/), [AdaptlyPost: zonas seguras 2026](https://adaptlypost.com/en/blog/social-media-safe-zones-2026-complete-guide), [Roblox Discovery](https://create.roblox.com/docs/production/promotion/discovery), [Roblox Newsroom: optimizing discovery (2026)](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox), [GamesRadar: Grow a Garden](https://www.gamesradar.com/games/mmo/with-21-million-concurrent-players-roblox-hit-grow-a-garden-is-bigger-than-half-of-steam-combined-but-players-are-already-flooding-another-far-weirder-competitor), [Pocketgamer.biz: Steal a Brainrot](https://www.pocketgamer.biz/robloxs-steal-a-brainrot-becomes-first-game-to-surpass-25m-concurrent-players), [Roblox DevEx](https://create.roblox.com/docs/production/monetization/developer-exchange).
