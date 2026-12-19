# out-d02e: OUT! Día 2 "empujón ×1, ×10, ×100"

- **Qué:** Día 2 con escalada progresiva: tres recompensas pequeñas (×1, ×10, ×100) en vez de una al final. Plan y guion reenviados por Pipe el 19-12-2026 (`serie-out/dia-02-v2-escalada.md`).
- **Material:** IMG_7878 (guion a cámara; exportación SDR del iPhone, solo se recodifica: ya trae su color). IMG_7905 (reacción al ×10) e IMG_7879 (reacción al ×100), en HDR, pasadas con `tools/hdr_to_sdr.py` (modo `iphone`). Cuatro grabaciones de Roblox Studio del 18-12-2026 (`make_clips.py`): ×1 (18-07), código del multiplicador (18-18), ×10 (18-23), ×100 (18-27: plano lejano, ángulo lateral, búsqueda y "Vi a Dios. Me dijo que no.").
- **Construir:** `python3 make_voice.py` (voz por tramos a 1,1x; 26,5 s; sin el arranque en falso "juego en Roblox" ni "coméntame ya mismo"), `python3 make_clips.py <carpeta de las grabaciones>`, transcribir `media/aroll.mp4` y corregir `words.json`, luego `python3 sfx.py && python3 build.py`.
- **Medios fuera de git:** todo `media/` y `renders/`. Música: pista 109bed7c de HeyGen (enlace duro desde `out-d01d`).
