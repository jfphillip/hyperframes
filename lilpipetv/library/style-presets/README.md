# Presets de look

Valores probados. Cambiarlos exige entrada en `learning/improvement-log/LOG.md`.

## brillante-dia (por defecto, plantilla short-mc)

- `renderer.toneMapping = THREE.NoToneMapping`, sin viñeta.
- Cielo: degradado `#5f9df0` → `#cfe6ff` como `scene.background`; niebla `#cfe6ff` 24-70.
- Luz: `HemisphereLight("#ffffff", "#8a8478", 2.4)` + `DirectionalLight("#fff2dc", 1.6)`.
- Medido: luminancia 129, esquina/centro 0,89.

## atardecer-cine (estilo de referencia, corregido)

- Degradado `#4a3f78` → `#9a72a8` → `#e2a0a0` → `#f4c9a2`, niebla `#d9a6a8`.
- `BokehPass` con foco por plano, `UnrealBloomPass` suave.
- Diferencia con `estilo`: `NoToneMapping` en vez de ACES y sin viñeta (la versión ACES midió esquina/centro 0,56, ver `knowledge/user-preferences/look-brillante.md`).

## cueva-pov (mama)

- Fondo y niebla `#0c0c10` 12-26, `HemisphereLight("#fff4e0", "#8a8478", 2.1)`, `NoToneMapping`.
- Medido: luminancia 91-95, esquina/centro 0,98 (pasa pese a ser cueva).
