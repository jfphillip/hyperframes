# out-d01c: OUT! Día 1 v3, gancho A (dinero)

- **Qué:** el Día 1 rehecho con el plan de Pipe del 12-12-2026 (`serie-out/dia-01-v3.md`). Primera de tres versiones A/B del día.
- **Material:** IMG_7769 (voz y cara), IMG_7770 (billete de $20), IMG_7771 (llega a la compu), IMG_7772 (frustración y celebración); las cuatro en HDR de iPhone pasadas a SDR con `tools/hdr_to_sdr.py` (hable, npl=100, el mismo color del original, sin filtros). Clips del juego del Día 1 y del Día 2.
- **Construir:** `python3 sfx.py && python3 build.py`. La voz (`media/aroll.mp4`) sale del corte por tramos de voz de IMG_7769 (`edl.json`, `cuts.json`) a 1,1x.
- **Medios fuera de git:** todo `media/` y `renders/`. La música es la pista 109bed7c de la biblioteca de HeyGen.
