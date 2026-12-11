---
id: review-out-d01b
title: "Revisión de out-d01b (OUT! Día 1, versión 2, gancho primero)"
type: registro
confidence: media
source: "Edición del 2026-12-11 con la toma nueva IMG_7749.mov y las grabaciones de pantalla del Día 1"
context: "Pipe pidió rehacer el Día 1 con gancho primero porque el Día 1 y el Día 2 no se hicieron virales"
evidence: "Pendiente: el video aún no está publicado"
limitations: "Sin métricas; la hipótesis del gancho primero no está medida"
results: "v1 (33,5 s): LE PAGUÉ $20 A UNA IA desde el fotograma 0, voz sin pausas, luz natural (HDR convertido con tone map), tarjeta de OUT! en 3D, tarjeta de $1.000, reacción en 'funcionó', cierre en la plataforma"
updated: 2026-12-11
tags: [proyecto, tiktok, out, serie, gancho, hdr]
summary: "Día 1 rehecho con gancho primero; la toma de iPhone venía en HDR y se convirtió con tone map para que no salga opaca"
status: en-revision
format: carro
---

# Revisión de out-d01b

## Luz: el HDR del iPhone

- La toma nueva viene en HDR (HEVC 10 bits, HLG, BT.2020). Hay que convertirla con tone map, o sale gris y opaca. Probablemente es lo que Pipe llamó "filtros que opacaron".
- Comparación en un fotograma:
  - sin convertir: gris y lavado;
  - `zscale` directo: blancos quemados;
  - `tonemap=mobius`: piel y pared naturales.
- Comando usado (sin filtros de color):
  `zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv:d=error_diffusion,format=yuv420p`
- Pipe pidió (2026-12-11): sin filtros, luz natural o más iluminado.

## Corte

- Pipe se equivocó en algunas partes y pidió usar la última versión de cada una:
  - "es el día uno de mi reto" (dos veces);
  - "la inteligencia artificial" (dos veces);
  - "así que abrí Roblox" (dos veces);
  - "le di Play y no funcionó / le di Play y funcionó".
- Fuera también:
  - "muchos ya la deben conocer";
  - "bueno, Claude lo hizo" (en el Día 1 v4 Pipe pidió quitar un cierre parecido).
- La pausa después de "le di Play…" son 0,8 s de silencio de la misma toma, con tics de reloj encima.
- Resultado: 21 piezas, 33,5 s, video y audio iguales. Revisado transcribiendo el resultado: no falta ni sobra ninguna palabra.

## Edición

- **El carro casi no sale**: 1,9 s en "este es el día uno de mi reto" y la reacción en "funcionó".
- **Arriba un solo texto**: `LE PAGUÉ $20 A UNA IA` 5 s.
- **Tarjetas**: la de OUT! es la del Día 2 en 3D. La de $1.000 cuenta de 0 a 1.000 con monedas cayendo y "ANTES DEL 31 DE MARZO" debajo.
- **Subtítulos**: mientras se escribe el pedido en el celular, bajan sobre el teclado (dentro de la zona segura) para no tapar el texto.

## v1 (render)

- 33,6 s, 1080x1920 a 30 fps; video 33,5 s y audio 33,6 s; -11,8 LUFS, pico -2,3 dBTP.
- `review.py`: FALLA solo por LUFS (fuera de la puerta por pedido de Pipe, igual que Día 1 y Día 2). Avisos: borde/centro 0,587 (no hay viñeta: los bordes oscuros son la interfaz oscura de Studio y el monitor) y plano más largo 7,2 s (apertura en Studio, que lleva texto arriba y subtítulos). Sin congelados, negro ni silencios. Luma media 100,2, primer fotograma 96,7.
- Fotogramas revisados (1, 8, 12, 16,7, 20,7, 28,7, 29,3 y 32 s): la cara de Pipe sale con luz natural, sin el gris del HDR; tarjeta OUT!, tarjeta del dinero, reacción y plataforma correctas.
- Entregada a Pipe para revisión.
