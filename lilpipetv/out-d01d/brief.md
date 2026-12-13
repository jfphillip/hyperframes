# out-d01d: OUT! Día 1 "destruir amistades"

- **Qué:** otro Día 1 con un enfoque distinto: el juego como protagonista (plan reenviado por Pipe el 13-12-2026, `serie-out/dia-01-v4-amistades.md`). No reemplaza a `out-d01c`.
- **Material:** IMG_7798 (una toma de todo el guion, cámara frontal, HDR de iPhone pasado con `tools/hdr_to_sdr.py`: color natural). Clips del juego del Día 2, la grabación cruda de Studio (plano cerrado lento de un empujón: `media/replay2.mp4`, raw 15,85 + 0,4 s, recorte 600x798 en 590,210, 2,2x más lento), billete, compu, IA y reacciones de `out-d01c` (enlaces duros).
- **Construir:** `python3 make_voice.py` (voz cortada por tramos con los umbrales de siempre, 1,1x; 24,0 s), transcribir `media/aroll.mp4` y corregir la ortografía en `words.json`, luego `python3 sfx.py && python3 build.py`.
- **Medios fuera de git:** todo `media/` y `renders/`. Música: pista 109bed7c de HeyGen, la misma de `out-d01c`.
