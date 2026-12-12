# out-d01c-c: OUT! Día 1 v3, gancho C (ambición)

- **Qué:** variante del Día 1 v3 para la prueba de ganchos (`learning/experiments/exp-003-ganchos-ab-out.md`). Solo cambia el arranque; desde "Mi videojuego se llama OUT!" es la misma edición que `out-d01c` (A).
- **Voz:** "Voy a intentar crear un juego viral de Roblox sin tener ni idea de cómo programar." Después: "Tengo hasta el 31 de marzo para conseguirlo." y el resto de A desde "Mi videojuego se llama OUT!". El gancho es una nota de voz de Pipe (Grabación del 12-12-2026, sin imagen), cortada con los mismos umbrales que A (`out-d01c/make_variant.py`) y unida a las frases de la toma de A; toda la voz a 1,1x.
- **Imagen del gancho:** Abre con el empujón de A y "¿UN JUEGO VIRAL SIN PROGRAMAR?" arriba; el juego en "crear un juego viral"; el pedido a la IA en el celular en "sin tener ni idea"; código con glitch en "cómo programar"; luego el calendario de A con el contador encima. Como el gancho no tiene cara, lo tapan b-roll y tarjetas.
- **Construir (desde `out-d01c/`):** `python3 make_variant.py c <audio>` (dos pasadas: la segunda con la transcripción del gancho recortado), luego `python3 sfx.py c && python3 build.py c`. `build.py` copia la configuración y enlaza los medios de A (enlaces duros).
- **Medios fuera de git:** todo `media/` y `renders/`.
