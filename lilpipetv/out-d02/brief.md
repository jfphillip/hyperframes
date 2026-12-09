# OUT! Día 2: ¿cuántos intentos para el empujón?

- **Serie**: "Día N creando un juego en Roblox con IA hasta ganar $1.000" (solo TikTok). Guion: `../serie-out/dia-02.md` (v3, 100/100 en `../serie-out/rubrica-guion.md`).
- **Pregunta del video**: ¿cuántos intentos le toma a la IA hacer el empujón? Respuesta real: **5** (dicho por Pipe el 9-12-2026; en pantalla se ven el intento 1 y el 5).
- **Material de Pipe**: toma del carro (`IMG_7731.MOV`, 3:03) y 4 grabaciones de pantalla de OBS del 8-12-2026 (pedido a Claude 22:08, Claude escribiendo el código 22:12, intento 1 en Studio 22:15, el empujón funcionando con Codex 22:33).
- **Montaje** (`build.py`, todo anclado a palabras con `W(i)`):
  - 0-4,9 s: título sobre el primer fotograma del juego (Codex quieto, vuelos 0), `¿CUÁNTOS INTENTOS?` e `INTENTO 0`.
  - "Si la IA no logra esto, no hay juego": Pipe en el carro.
  - "Faltan 23 días… la mecánica de empujar": tarjeta de la isla con 8 jugadores quietos y el botón EMPUJAR gris y tachado.
  - "¿Cuántos intentos crees…?": carro, la pregunta grande.
  - "Yo no sé programar… lo escribe Claude": Claude escribiendo código.
  - "Y en mi juego OUT!…": tarjeta de OUT! (jugadores empujados, corona).
  - El pedido: la grabación del prompt. "Créame un muñeco de pruebas que se llame Codex": el código de Codex y zoom a su nombre.
  - Intento 1 (cae sin isla, ✗), intentos 2-4 sobre el código de Studio, intento 5 (✓) con el empujón real; "lo saqué volando" cae justo en el ¡PUM! del juego.
  - Cola sin voz: Codex vuelve ("Volví. Y estoy MUY enojado"), `5 INTENTOS` y `MAÑANA, DÍA 3: OTRA MECÁNICA CLAVE`.
- **Sonido**: `sfx.py` (ticks del contador, silbido de caída, ding del ✓, golpe en el ¡PUM!) a 0,35 bajo la voz. Voz remasterizada como el Día 1 v3 (más fuerte, preferencia de Pipe).
- **Privacidad**: los recortes de pantalla quitan la lista de chats de Claude (nombre y otros proyectos), OBS, la barra de Windows y los paneles de chat y People de Roblox.
