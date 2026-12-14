---
id: pantalla-completa
title: "El juego a pantalla completa, sin franjas"
type: preferencia
confidence: media
source: "Mensaje de Pipe del 2026-12-14 sobre out-d01d v3"
context: "Clips de juego (grabaciones de Roblox Studio, más anchas que el formato vertical) en los TikTok de la serie OUT!"
evidence: "Ante las franjas oscuras que tapaban las bandas borrosas de los clips del juego en out-d01d v3: 'No me gustan las franjas en todo el video. Se corta la imagen y el formato es para celular'"
limitations: "Una sola reacción. No dijo nada de una tarjeta oscura detrás del texto de arriba, que es lo que se usó en su lugar; tampoco del botón EMPUJAR cortado a la derecha, que es el precio de llenar la pantalla"
results: "out-d01d v4: el juego llena 1080x1920 (escala 1920/1400 sobre la zona nítida), el recorte horizontal se elige por clip para que el jugador y Codex queden dentro; el texto de arriba va sobre una tarjeta oscura para que se lea encima de los globos y ¡PUM! del juego"
updated: 2026-12-14
tags: [roblox, out, encuadre, franjas, vertical, tiktok]
summary: "El juego llena la pantalla del celular; nada de franjas oscuras ni bandas borrosas arriba y abajo"
---

# El juego a pantalla completa

**Preferencia (Pipe, 14-12-2026):** los clips del juego llenan toda la pantalla vertical. Las franjas oscuras de la v3 "cortan la imagen".

## Cómo se hace

- Los clips `d02_*` traen el juego en la franja nítida y 260-1660 (1080x1400) con bandas borrosas arriba y abajo. Escalar 1920/1400 = 1,371 llena la altura exacta sin mostrar las bandas.
- A lo ancho solo caben 787 px de los 1080 de origen. No entran a la vez el jugador (a la izquierda) y el botón EMPUJAR (a la derecha). Prioridad: el jugador y Codex. El botón queda debajo de los botones de TikTok de todas formas.
- Los globos del juego ("¡MI NARIZ!", "¡PUM!") suben hasta la zona del texto de arriba. Una tarjeta oscura detrás del texto lo mantiene legible. Bajar el juego deja ver una banda borrosa fina, así que no se baja.
