---
name: lp-research
description: Investigación competitiva para LilPipeTv (Shorts de Minecraft en español). Úsala para "investiga el nicho", "qué está funcionando", "busca outliers", "analiza este canal" o antes de elegir el tema de un video. Mide cada video contra la mediana de su canal, guarda snapshots fechados y deja la evidencia en la memoria.
---

# lp-research

Trabaja desde `lilpipetv/`. Protocolo completo: `lilpipetv/system/investigacion.md`.

1. Memoria primero: `python3 tools/kb.py search <tema>` y leer las entradas que salgan (preferencias y experimentos fallidos incluidos).
2. Canal propio: si el último `learning/performance-metrics/*-lilpipetv-shorts.json` tiene más de 30 días, `python3 tools/channel.py snapshot @LilPipeTv`. Comparar con el anterior: `python3 tools/channel.py diff viejo.json nuevo.json`.
3. Nicho: `python3 tools/channel.py outliers @CanalA @CanalB ... --min 2` (guarda el informe en `learning/research-history/`).
4. Para los outliers: títulos y comentarios públicos (yt-dlp `--write-comments --skip-download`). Nunca bajar ni decir que se vio un video que no se pudo ver; el video solo se analiza si el usuario sube la grabación.
5. Desarmar el patrón sin copiar guion, voz, música ni identidad visual, y guardar lo transferible: `python3 tools/kb.py new knowledge/viral-patterns <slug> --type observacion` (o `competitor-analysis`). Llenar fuente, fecha, evidencia (veces la mediana) y limitaciones.
6. `python3 tools/kb.py index`.

Si falta yt-dlp: `pip install --target ~/.cache/lilpipetv/pydeps yt-dlp` (ya usado en el proyecto; queda fuera del repo).
Los temas salen de aquí y de `video-perfecto-youtube`, no de los videos de referencia del usuario (esos son de estilo).
