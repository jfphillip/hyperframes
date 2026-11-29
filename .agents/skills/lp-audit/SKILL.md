---
name: lp-audit
description: Auditoría del sistema de producción de LilPipeTv (memoria válida, índice al día, texturas y renders fuera de git, proyectos completos, skills coherentes, experimentos vencidos, pruebas). Úsala al empezar una sesión de trabajo larga, después de cambios grandes o para "audita el sistema".
---

# lp-audit

Trabaja desde `lilpipetv/`.

1. `python3 tools/audit.py` (con `--write` guarda el informe en `learning/skill-evaluations/`).
2. `python3 -m unittest discover -s tools/tests`.
3. `python3 tools/kb.py stale`: entradas viejas e hipótesis sin probar.
4. Para cada proyecto que se vaya a tocar: `python3 tools/mc_assets.py --check <proyecto>` (el contenedor borra las texturas entre sesiones; `mc_assets.py <proyecto>` las recupera).
5. Arreglar errores; los avisos se anotan o se resuelven. Si algo del sistema necesita cambiar, `/lp-evolve`.
