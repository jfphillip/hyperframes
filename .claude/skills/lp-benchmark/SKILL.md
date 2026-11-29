---
name: lp-benchmark
description: Compara un Short de LilPipeTv con otra versión, con un video anterior del canal o con una referencia que el usuario subió, usando medidas objetivas (brillo, viñeta, volumen, planos, primeros fotogramas). Úsala para "compara", "¿está mejor que el anterior?", "¿se parece a la referencia?".
---

# lp-benchmark

Trabaja desde `lilpipetv/`.

1. `python3 tools/review.py a.mp4 --out <dir-a>` y `python3 tools/review.py b.mp4 --out <dir-b>` (una referencia del usuario también vale si la subió como archivo).
2. `python3 tools/review.py compare <dir-a>/review.json <dir-b>/review.json`.
3. Mirar las dos hojas de contactos lado a lado; describir diferencias de encuadre, ritmo, texto y look con tiempos concretos.
4. Para comparar con un video publicado sin archivo: solo metadatos públicos (`channel.py snapshot`), nunca descargar de YouTube.
5. Si el resultado enseña algo reutilizable, `/lp-learn`.

Las medidas son evidencia, no veredicto: un plano largo o una escena oscura pueden ser intencionales y se justifican.
