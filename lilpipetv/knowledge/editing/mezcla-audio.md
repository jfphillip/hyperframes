---
id: mezcla-audio
title: "Mezcla y masterización del audio"
type: hecho
confidence: alta
source: "Pipeline usado en todos los renders de la sesión; verificado con review.py el 2026-11-29 (-14,6 LUFS, -1,7 dBTP)"
context: "Postproceso de cada video"
evidence: "ffmpeg con acompressor + loudnorm=I=-14:TP=-1.5:LRA=9 deja el video en la puerta de volumen"
limitations: "La música de HeyGen exige un parámetro query; la de Minecraft oficial no se usa (no es libre aunque el usuario lo creía)"
results: "Puerta lufs_integrated de review.py"
updated: 2026-11-29
tags: [audio, mezcla, loudnorm, musica, sfx]
summary: "Voz 1.0, música ~0.16-0.18, SFX sincronizados; final -14 LUFS / -1.5 dBTP"
---

# Mezcla y masterización del audio

```bash
ffmpeg -i render.mp4 -c:v copy -af "acompressor=threshold=-18dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=9" -c:a aac -b:a 192k final.mp4
```

- SFX: `library/sound-design/sfxlib.py` (45 efectos sintetizados, deterministas).
- Música: `GET https://api.heygen.com/v3/audio/sounds?type=music&query=...&limit=N`.
