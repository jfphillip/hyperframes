---
id: exp-002-umbral-vineta
title: "EXP-002: calibrar la puerta de oscuridad con el juicio del usuario"
type: experimento
confidence: baja
source: "Calibración del 2026-11-29 (knowledge/user-preferences/look-brillante.md)"
context: "Cada video que el usuario vea"
evidence: "3 videos medidos: estilo 0.56, mama 0.98, plantilla 0.81"
limitations: "n=3"
results: "Pendiente"
updated: 2026-11-29
tags: [experimento, look, brillo, review]
summary: "Juntar 5 juicios del usuario para endurecer la puerta de viñeta"
status: abierto
deadline: 2027-02-28
---

# EXP-002: calibrar la puerta de oscuridad con el juicio del usuario

- Cada vez que el usuario comente el brillo de un video, anotar su juicio y la medida `edge_center_ratio` de `review.json`.
- Con 5 casos sin contradicción, pasar `edge_center_ratio_min` a `fail` (anotarlo en el LOG).
