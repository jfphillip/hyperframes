---
id: metricas-disponibles
title: "Qué métricas existen y de dónde salen"
type: hecho
confidence: media
source: "Uso de yt-dlp en la sesión (listado plano de un canal) y funciones conocidas de YouTube Studio"
context: "Aprender del rendimiento real"
evidence: "tools/channel.py snapshot @LilPipeTv (2026-11-29) devolvió id, título y vistas de 60 Shorts; el listado plano no trae fecha de subida ni duración"
limitations: "Los nombres de métricas de Studio pueden cambiar; aquí no hay acceso a Studio"
results: "channel.py guarda snapshots públicos y channel.py log registra lo que el usuario comparta de Studio"
updated: 2026-11-29
tags: [metricas, analytics, youtube, studio]
summary: "Públicas: vistas redondeadas. Privadas (retención, deslizados) solo si el usuario las comparte"
---

# Qué métricas existen y de dónde salen

- Públicas (yt-dlp, sin descargar video): título, vistas redondeadas, comentarios públicos.
- Privadas (YouTube Studio, solo vía el usuario): retención por segundo, duración media vista, porcentaje que vio en vez de deslizar, suscriptores ganados, fuentes de tráfico.
- Nunca estimar las privadas. Si el usuario comparte números: `python3 tools/channel.py log <proyecto> --video <id> clave=valor`.
