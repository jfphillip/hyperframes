# out-d03: OUT! Día 3 "el poder más injusto" (congelar + megaempujón)

- **Qué:** Día 3. Congelar a un enemigo y combinar ese poder con el megaempujón del Día 2. Plan reenviado por Pipe el 21-12-2026 (`serie-out/dia-03-v3-congelar.md`).
- **Material:**
  - IMG_7955 (guion a cámara; SDR del iPhone girado -90, solo se recodifica).
  - La grabación de Roblox Studio del 21-12-2026 00:40:37: código de CONGELAR, intento A con carga y ¡¡KABOOM!!, intento B con "B-b-b-brrrr…" y ¡PUM!.
  - El ×100 del Día 2 (`out-d02e/media/g_x100.mp4`, enlace duro).
- **Construir:**
  1. `python3 make_voice.py`: voz por tramos a 1,0x, 24,4 s. Se quitan los dos arranques del gancho, "le pedí a mi", el segundo "Creo que mis amigos…" y "nos vemos en el próximo video".
  2. `python3 make_clips.py <carpeta de las grabaciones>`.
  3. `words.json` sale de transcribir cada tramo por separado, con la ortografía corregida (congelo, IA, ocurrió, megaempujón).
  4. `python3 sfx.py && python3 build.py`.
- **Estilo (regla de Pipe desde este día, `knowledge/user-preferences/menos-texto-mas-musica.md`):**
  - Subtítulos de 56 px en y 1150, de una línea.
  - Sin texto arriba, contador ni sellos. Sin acercamientos.
  - Una sacudida, en el ¡¡KABOOM!!.
  - Música sin bajadas a 0,4 (unos 11 LU bajo la voz) y solo 6 efectos de sonido.
- **Medios fuera de git:** todo `media/` y `renders/`.
