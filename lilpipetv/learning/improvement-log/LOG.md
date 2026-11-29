# Registro de mejoras del sistema

Cada cambio al sistema (herramientas, reglas, umbrales, skills) se anota aquí: fecha, qué, por qué (evidencia), cómo se probó, estado (experimental | confirmado) y cómo revertirlo. Protocolo en `system/evolucion.md`.

## 2026-11-29 — Sistema de producción con memoria (v1)

- **Qué**: memoria (`knowledge/`, `learning/`, `INDEX.md`), ciclo obligatorio (`system/ciclo.md`), protocolos de investigación, ideas, retención, crítica, aprendizaje, evolución y QA; herramientas `kb.py`, `channel.py`, `review.py`, `critique.py`, `mc_assets.py`, `new_project.py`, `audit.py`; biblioteca `library/` (motor, SFX, plantilla); skills `.claude/skills/lp-*`.
- **Por qué**: directiva del usuario de convertir el repositorio en un sistema que aprende de cada video. Problemas observados: 7 de 7 animados bajo la mediana sin registro de qué se aprendió; librería de SFX copiada en 10 scripts; texturas y renders perdidos al reiniciarse el contenedor sin forma automática de recuperarlas; ninguna verificación objetiva del brillo pese a la queja del usuario.
- **Cómo se probó**: `python3 -m unittest discover -s tools/tests`; render real de la plantilla (4 s); `review.py` sobre el render con y sin viñeta artificial; snapshot real de @LilPipeTv; extracción de texturas de 3 proyectos verificada; `audit.py`.
- **Estado**: experimental (pasa a confirmado tras 2 producciones con el ciclo completo).
- **Revertir**: `git revert` del commit; los proyectos y scripts anteriores no se modificaron.

## 2026-11-29 — Puerta de oscuridad basada en esquinas

- **Qué**: `review.py` mide esquina más oscura / centro y suelo de sombras; `gates.json` añade `edge_center_ratio_min` (0,7, warn) y `shadow_floor_min` (40, warn).
- **Por qué**: la luminancia media no separa el video que el usuario vio oscuro (estilo, 91-97) del aceptado (mama, 91-95). Las esquinas sí (0,56 frente a 0,98).
- **Cómo se probó**: 3 fotogramas de estilo y de mama, la plantilla y la plantilla con viñeta artificial (0,24 → aviso).
- **Estado**: experimental (EXP-002 para pasar a fail).
