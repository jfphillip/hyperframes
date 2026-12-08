---
id: review-out-d01
title: "Revisión de out-d01 (OUT! Día 1, TikTok)"
type: registro
confidence: media
source: "Edición del 2026-12-08 con los clips que mandó Pipe (carro, pantalla del celular, Studio, plataforma, reacción, audio de WhatsApp)"
context: "Serie OUT! en TikTok, primer episodio; primer video de la serie con Pipe a cámara"
evidence: "Pendiente: el video aún no está publicado"
limitations: "Sin métricas todavía; dura 80 s, más que la puerta de 60 s del sistema (decisión de historia, a confirmar con Pipe)"
results: "Render v1 entregado para revisión"
updated: 2026-12-08
tags: [proyecto, tiktok, out, serie, carro]
summary: "Día 1 de OUT!: quién es, qué juego hace, con qué IA, la meta y la primera plataforma"
status: en-revision
format: carro
---

# Revisión de out-d01

## Qué es

Día 1 de "Día N creando un juego en Roblox con IA hasta ganar $1.000", solo TikTok.

## Cómo se hizo

- `media/aroll.mp4`: la toma del carro (3:39) sin pausas ni repeticiones, con el audio de WhatsApp ("Y ahí está… o yo") en su lugar. Cortes por silencio (RMS por 0,25 s) y verificados transcribiendo el resultado con whisper `small --language es`.
- `build.py` genera `index.html`: contador arriba, título, subtítulos por frases, clips de pantalla, tarjeta animada de OUT!, fechas y el contador de dinero que pasa de $0 a -$20.
- Los videos (`media/`, `renders/`) no van a git.

## Notas de producción

- Whisper alarga las palabras en tomas con pausas largas: transcribir la versión sin pausas da tiempos fiables.
- `ffmpeg` con 26 trims en un solo filtro se quedó sin memoria; cortar pieza por pieza y unir con concat sí funciona.
- Lo genuino de la toma (pagó la suscripción de $20, "lo hizo Claude… o yo") funciona mejor que el guion leído: se dejó.
