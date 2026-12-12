# out-d01c-b: OUT! Día 1 v3, gancho B (fecha límite)

- **Qué:** variante del Día 1 v3 para la prueba de ganchos (`learning/experiments/exp-003-ganchos-ab-out.md`). Solo cambia el arranque; desde "Mi videojuego se llama OUT!" es la misma edición que `out-d01c` (A).
- **Voz:** "Tengo hasta el 31 de marzo para ganar mil dólares con un videojuego que todavía no existe por completo." Después: "Y hay un pequeño problema: ¡no sé programar!" y el resto de A desde "Mi videojuego se llama OUT!". El gancho es una nota de voz de Pipe (Grabación del 12-12-2026, sin imagen), cortada con los mismos umbrales que A (`out-d01c/make_variant.py`) y unida a las frases de la toma de A; toda la voz a 1,1x.
- **Imagen del gancho:** Abre con el calendario ya en pantalla pasando hojas hasta el 31 (cae en "31"); empujón en "ganar"; $0 → $1.000 late en "mil"; el juego en "videojuego"; el prototipo del Día 1 en "todavía no existe". Como el gancho no tiene cara, lo tapan b-roll y tarjetas.
- **Construir (desde `out-d01c/`):** `python3 make_variant.py b <audio>` (dos pasadas: la segunda con la transcripción del gancho recortado), luego `python3 sfx.py b && python3 build.py b`. `build.py` copia la configuración y enlaza los medios de A (enlaces duros).
- **Medios fuera de git:** todo `media/` y `renders/`.
