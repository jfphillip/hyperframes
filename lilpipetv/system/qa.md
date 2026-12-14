# Control de calidad técnico

| Paso               | Comando                                                                                                              | Bloquea si                                                                                                          |
| ------------------ | -------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Texturas presentes | `python3 tools/mc_assets.py --check <proyecto>`                                                                      | falta alguna referenciada                                                                                           |
| Estructura HTML    | `npx hyperframes lint` (en el proyecto)                                                                              | hay errores                                                                                                         |
| Navegador          | `npx hyperframes check`                                                                                              | errores de runtime. En escenas 3D pesadas suele agotar el tiempo ("no progress for 120 s"): sustituir por snapshots |
| Fotogramas clave   | `npx hyperframes snapshot --at t1,t2 --no-end --timeout 180000 -o sn`                                                | algo roto a la vista                                                                                                |
| Render             | `npx hyperframes render --output x.mp4` (en segundo plano: ~1 s por fotograma en escenas 3D, ~0,3 s en la plantilla) | falla                                                                                                               |
| Mezcla             | `ffmpeg ... -af "acompressor=threshold=-18dB:ratio=3,loudnorm=I=-14:TP=-1.5:LRA=9"`                                  |                                                                                                                     |
| Objetivo           | `python3 tools/review.py x.mp4 --project <p>`                                                                        | una puerta `fail`                                                                                                   |
| Crítica            | `python3 tools/critique.py score <p>/review/critica-rN.json`                                                         | no dice ENTREGAR                                                                                                    |
| Sistema            | `python3 tools/audit.py` y `python3 -m unittest discover -s tools/tests`                                             | errores                                                                                                             |

## Errores conocidos y su arreglo

- Cubo blanco fantasma: un mesh sin textura visible → ocultarlo (`visible = false`) cuando no tiene `map`.
- Render lento o `check` que no termina: agrupar cubos en `InstancedMesh` (`Blocks` de `mc.js`), sombras pequeñas o apagadas.
- Brazo en primera persona fuera de cuadro en vertical: escala 0,55, posición (0,16, -0,16, -0,42).
- Sol con cuadro negro: no usar textura aditiva sobre canvas transparente; sol en CSS.
- `EffectComposer` es opaco: el cielo va en `scene.background`.
- HeyGen "unable to parse raw data as unicode": cuerpo UTF-8 (`ensure_ascii=False`, `--data-binary`). "upstream request failed": reintentar.
- Pre-commit: formatear archivos vendorizados con oxfmt; los minificados están ignorados en `.oxlintrc.json`.

- **Voz sin repeticiones:** transcribir cada tramo de voz por separado y compararlo con el guion; si un tramo empieza con las mismas palabras que el anterior, es un arranque en falso y se corta (`knowledge/editing/repeticiones-en-la-toma.md`).
