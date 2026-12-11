---
id: look-brillante
title: "Los videos tienen que verse brillantes, sin filtro oscuro"
type: preferencia
confidence: alta
source: "Usuario tras la prueba de estilo (noviembre 2026): 'El video se ve oscuro todavía como los antiguos videos no sé si es algún efecto que le pones'"
context: "Todo render 3D del canal"
evidence: "La prueba 'estilo' usaba ACESFilmicToneMapping + viñeta y el usuario la vio oscura. Medición 2026-11-29: esquina más oscura/centro estilo 0.56 vs mama 0.98 y plantilla 0.81; la luminancia media NO los separa (estilo 91-97, mama 91-95)"
limitations: "Calibración con solo 3 videos y 3 fotogramas cada uno; 'brillante' también depende de saturación y contraste, no medidos como puerta"
results: "Desde 'mama': NoToneMapping, sin viñeta, luz hemisférica fuerte. review.py avisa si esquina/centro < 0.7"
updated: 2026-12-11
tags: [look, render, brillo, vineta, tone-mapping]
summary: "NoToneMapping, sin viñeta, luz fuerte; la viñeta es lo que se percibe como oscuro"
---

# Los videos tienen que verse brillantes, sin filtro oscuro

Regla: `renderer.toneMapping = THREE.NoToneMapping`, sin viñeta, `HemisphereLight` intensa (2,1-2,4) y cielo como `scene.background`.

Lo que se aprendió midiendo (`tools/review.py`, 2026-11-29):

| Video                         | Juicio del usuario | Luminancia media | Esquina más oscura / centro | Suelo de sombras (YLOW) |
| ----------------------------- | ------------------ | ---------------- | --------------------------- | ----------------------- |
| estilo (ACES + viñeta)        | "se ve oscuro"     | 91-97            | 0.56                        | 23-44                   |
| mama (NoToneMapping)          | sin queja          | 91-95            | 0.98                        | 39-57                   |
| plantilla short-mc            | (prueba propia)    | 129              | 0.81-0.89                   | 88-90                   |
| plantilla + viñeta artificial | (prueba propia)    | 54               | 0.24                        | 14.5                    |

Conclusión provisional: la sensación de oscuro viene de la viñeta y de las sombras profundas, no del brillo medio. La puerta `edge_center_ratio_min` es `warn` hasta tener 5 videos juzgados por el usuario.

## 2026-12-11: video de Pipe a cámara (serie OUT!)

- Tipo: preferencia. Confianza: alta.
- "No le pongas filtros al video, se me opacó. La idea es que se vea luz natural o más iluminado."
- Las tomas del iPhone pueden venir en HDR (HLG): se convierten a SDR con tone map (`tonemap=mobius`), nunca sin convertir ni con filtros de color. Detalle en `learning/project-reviews/out-d01b.md`.
