---
id: rendimiento-por-grupo-lilpipetv
title: "Qué supera la mediana en LilPipeTv (últimos 60 Shorts)"
type: observacion
confidence: media
source: "Snapshot público learning/performance-metrics/2026-11-29-lilpipetv-shorts.json"
context: "Elegir formato e idea para el canal"
evidence: "Mediana 3.850 vistas (n=60). Serie tutorial/casita: mediana 6.600 (1,71x, n=28). Historias nostálgicas o 'reales': 8.300 (2,16x, n=6). Shorts animados producidos en esta sesión: 1.500 (0,39x, n=7)"
limitations: "Grupos armados por título con expresiones regulares; vistas redondeadas; sin fechas, así que los videos nuevos tienen menos tiempo acumulando vistas; correlación, no causa"
results: "Pendiente: comparar con el próximo snapshot"
updated: 2026-11-29
tags: [canal, outliers, formato, serie, nostalgia, animacion]
summary: "Serie tutorial 1,7x y nostalgia 2,2x la mediana; nuestros animados 0,4x"
---

# Qué supera la mediana en LilPipeTv (últimos 60 Shorts)

Medido el 2026-11-29 con `tools/channel.py snapshot @LilPipeTv`:

| Grupo (por título)                                                                                 | n   | Mediana | Veces la mediana del canal |
| -------------------------------------------------------------------------------------------------- | --- | ------- | -------------------------- |
| Serie TUTORIAL / Casita fácil parte N                                                              | 28  | 6.600   | 1,71x                      |
| Historias nostálgicas o "reales" (volví a mi viejo mundo, la cabaña...)                            | 6   | 8.300   | 2,16x                      |
| Shorts animados de esta sesión (POV 5 minutos, Kaizen, Rango F, 10 mundos, trampa, puerta secreta) | 7   | 1.500   | 0,39x                      |
| POV con "situación real" (incluye "se te cae el internet", 1.600)                                  | 4   | 2.250   | 0,58x                      |
| GTA 6                                                                                              | 3   | 2.100   | 0,55x                      |

Los mayores del período: "Easy House in MINECRAFT Part 85" 29 K (7,5x), "TUTORIAL Minecraft parte 96" 28 K, "Minecraft pero lo compre en temu" 26 K, "I went back to my old Minecraft world… and I met the kid I left behind" 24 K.

Lectura: lo que funciona hoy en el canal es la serie con el usuario construyendo y las historias nostálgicas en primera persona. Los animados hechos aquí no han superado la mediana todavía, incluido el POV de una situación real. Ver `failed-experiments/animados-bajo-mediana.md`.
