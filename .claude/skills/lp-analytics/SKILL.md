---
name: lp-analytics
description: Lee el rendimiento real de los Shorts de LilPipeTv (snapshots públicos y números de YouTube Studio que comparta el usuario) y lo convierte en aprendizaje sin sacar reglas de un solo video. Úsala para "cómo le fue al video", "mira mis estadísticas", "por qué no funcionó", o cuando el usuario pega datos o capturas de Studio.
---

# lp-analytics

Trabaja desde `lilpipetv/`.

1. Snapshot nuevo: `python3 tools/channel.py snapshot @LilPipeTv`; crecimiento: `python3 tools/channel.py diff <anterior> <nuevo>`.
2. Números de Studio del usuario: `python3 tools/channel.py log <proyecto> --video <id> clave=valor ...` (vistas, duración media, porcentaje visto, vio vs deslizó, suscriptores). Para una curva de retención exportada, la skill `youtube-agent:yt-retention` ayuda a leerla.
3. `python3 tools/channel.py report`: rendimiento por formato con tamaño de muestra; con n<3 dice "insuficiente".
4. Comparar siempre contra la mediana del canal en la misma fecha. Separar lo medido de lo que se interpreta.
5. Cruzar con la nota de la crítica del proyecto (`learning/project-reviews/`): si notas altas dan resultados bajos repetidamente, proponer ajustar la rúbrica con `/lp-evolve`.
6. Guardar conclusiones con `/lp-learn`.
