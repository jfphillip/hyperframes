---
name: lp-evolve
description: Mejora de forma segura las herramientas, reglas, umbrales o skills del sistema de LilPipeTv (justificado, probado, comparado, reversible y registrado). Úsala cuando algo falla repetidamente, cuando una auditoría o las métricas piden un cambio, o para "mejora el sistema".
---

# lp-evolve

Protocolo: `lilpipetv/system/evolucion.md`.

1. Justificar con evidencia (registro, feedback, métrica o auditoría). No cambiar reglas fundamentales por opinión propia.
2. Hacer el cambio sin romper lo que funciona (los proyectos antiguos no se reescriben).
3. Probar: `cd lilpipetv && python3 -m unittest discover -s tools/tests`, y la prueba específica del cambio (p. ej. `review.py` antes y después, render corto de la plantilla).
4. Comparar antes y después y anotar los números.
5. Registrar en `lilpipetv/learning/improvement-log/LOG.md` (qué, por qué, prueba, estado experimental o confirmado, cómo revertir). Un commit por cambio.
6. Para crear o mejorar una skill, usar `skill-creator`. Las skills del canal van en `.claude/skills/lp-*`, nunca en `skills/` (catálogo público del producto).

Sin autorización del usuario no se tocan credenciales, permisos, `.claude/settings.json`, la configuración del entorno, ni se publica, se gasta dinero o se instalan dependencias sensibles.
