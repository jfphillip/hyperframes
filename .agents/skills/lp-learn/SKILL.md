---
name: lp-learn
description: Guarda lo aprendido de un video, del feedback del usuario o de métricas en la memoria de LilPipeTv, con tipo (hecho, observación, hipótesis, preferencia) y confianza. Úsala al terminar un video, cuando el usuario opine sobre un video ("se ve oscuro", "me gusta") o comparta números, o para "recuerda esto".
---

# lp-learn

Trabaja desde `lilpipetv/`. Reglas: `lilpipetv/system/aprendizaje.md`.

1. Feedback del usuario: textual y con fecha en `learning/feedback/` (tabla de citas).
2. Métricas que comparta: `python3 tools/channel.py log <proyecto> --video <id> views=... avg_view_pct=... viewed_vs_swiped=...`. No estimar las que falten.
3. Registro del proyecto: completar `learning/project-reviews/<nombre>.md` (APRENDER).
4. Conocimiento: buscar primero si ya existe (`python3 tools/kb.py search ...`). Si existe, actualizar `evidence`, `results`, `confidence` y `updated`; si contradice, bajar la confianza o cambiar el tipo, sin borrar la historia. Si no existe: `python3 tools/kb.py new knowledge/<tema> <slug> --type <tipo> --title "..."`.
5. Tipo correcto: preferencia (lo pidió el usuario), hecho (verificado), observación (visto en datos, causa no aislada), hipótesis (sin probar). Un video no hace una regla.
6. `python3 tools/kb.py validate` y `python3 tools/kb.py index`.
