# Biblioteca reutilizable de LilPipeTv

Lo que un video nuevo debe tomar de aquí en vez de copiarlo de otro proyecto. `tools/new_project.py` copia `engine/` y la plantilla; los proyectos antiguos conservan su propia copia (es la que se usó para renderizarlos).

| Carpeta                                | Contenido                                                                                                                                                         | Estado                                                   |
| -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| `engine/`                              | `three.module.js` (r160), `gsap.min.js`, `mc.js` (bloques, jugador, brazo, skins, fuente del juego), `fontmap.js`, `post/` (EffectComposer, Bokeh, Bloom, Output) | confirmado (internet-mc, estilo, mama, plantilla)        |
| `sound-design/sfxlib.py`               | 45 efectos sintetizados deterministas (`python3 sfxlib.py demo.wav` los toca todos)                                                                               | confirmado (extraído de sfx2-sfx10)                      |
| `reusable-templates/short-mc/`         | Composición base: isla de hierba, personaje con skin del juego, título slam, subtítulo, marca, look brillante                                                     | confirmado (lint 0/0, render 4 s, review PASA con audio) |
| `reusable-templates/brief.md`          | Ficha INVESTIGAR + PLANIFICAR                                                                                                                                     | experimental                                             |
| `reusable-templates/project-review.md` | Registro del ciclo de un proyecto                                                                                                                                 | experimental                                             |
| `style-presets/`                       | Ajustes de look por formato                                                                                                                                       | experimental                                             |

## Componentes que todavía viven en proyectos

Se mueven aquí cuando un segundo video los necesite (no antes: evita abstraer sin uso real).

| Componente                                                | Dónde está                                  | Qué hace                                |
| --------------------------------------------------------- | ------------------------------------------- | --------------------------------------- |
| Pantalla de muerte, conexión perdida                      | `internet-mc/index.html`                    | UI del juego con textos de `es_es.json` |
| Menú de pausa, "Guardando", apagado CRT, cursor           | `mama/index.html`                           | Secuencia de salir del juego            |
| HUD (corazones, comida, hotbar, mira)                     | `mama/index.html`, `internet-mc/index.html` | HUD de supervivencia con sprites reales |
| Cofre, notificación de logro, chat                        | `estilo/index.html`                         | UI como recurso narrativo               |
| Creeper con mecha y explosión                             | `mama/index.html`                           | Entidad + partículas `explosion_0-15`   |
| Grietas al minar                                          | `mama/index.html`                           | `destroy_stage_0-9` sobre el bloque     |
| Brazo en primera persona con pico                         | `mama/index.html`                           | `makeArm` + item como sprite            |
| Profundidad de campo por plano y nombres sobre personajes | `estilo/index.html`                         | `BokehPass` + sprites                   |
| Impacto, rebobinado VHS, congelado                        | `trampa/index.html`                         | Recursos de edición                     |
