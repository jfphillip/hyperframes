---
name: lp-edit
description: Produce un Short de LilPipeTv de principio a fin con el ciclo obligatorio (investigar, planificar, crear, evaluar, criticar, mejorar, validar, aprender). Úsala para "haz el video", "hagamos este short", "edítalo", "otro video" o cuando el usuario pasa un guion. Minecraft con texturas reales, voz Pipe Español, máximo 60 s, vertical.
---

# lp-edit

Trabaja desde `lilpipetv/`. Leer `lilpipetv/CLAUDE.md` y seguir `lilpipetv/system/ciclo.md` con sus casillas. Un video no está terminado porque renderizó.

1. **Investigar y planificar**: `python3 tools/kb.py search <tema>`; idea puntuada (`/lp-ideas`) o la del usuario; llenar `brief.md`.
2. **Crear**: `python3 tools/new_project.py <nombre> --title "..." --duration N --format cine|pov` (copia el motor, la plantilla y las texturas). Composición según `/hyperframes`; voz con HeyGen (`knowledge/user-preferences/voz-pipe.md`); SFX con `library/sound-design/sfxlib.py`. `npx hyperframes lint` y snapshots de los momentos clave antes del render completo, que va en segundo plano.
3. **Evaluar**: mezcla final a -14 LUFS (`knowledge/editing/mezcla-audio.md`) y `python3 tools/review.py <video> --project <nombre>`; mirar `review/contact-sheet.png` y los fotogramas de 0, 1 y 3 s.
4. **Criticar y mejorar**: `/lp-critique`. Máximo 3 rondas.
5. **Validar**: review PASA, crítica ENTREGAR, lint limpio. Entregar al usuario el MP4 con decisiones y riesgos.
6. **Aprender**: `/lp-learn`.

Reglas fijas: look brillante (sin ACES ni viñeta), texto dentro de 168-1330 px, texturas nunca en git, nada de Date.now ni Math.random sin semilla.
