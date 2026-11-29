---
id: review-{{NAME}}
title: "Revisión de {{NAME}}"
type: registro
confidence: media
source: "Producción propia"
context: "Formato {{FORMAT}}"
evidence: "Pendiente: tools/review.py y tools/critique.py"
limitations: "Sin métricas públicas todavía"
results: "Pendiente"
updated: { { DATE } }
tags: [proyecto, { { FORMAT } }]
summary: "Registro del ciclo de {{NAME}}"
status: en-produccion
format: { { FORMAT } }
---

# {{NAME}}

## 3. CREAR

- Decisiones tomadas y por qué.

## 4. EVALUAR (objetivo, `tools/review.py`)

- Pegar aquí el resumen de `review.py` (duración, LUFS, luminancia, cortes, primer fotograma).

## 5. CRITICAR (`tools/critique.py`)

- Ronda 1: puntuaciones por crítico y evidencia.

## 6. MEJORAR

- Cambios hechos por cada problema encontrado.

## 7. VALIDAR

- [ ] `npx hyperframes lint` sin errores
- [ ] `npx hyperframes check` o snapshots revisados
- [ ] `review.py` sin fallos de puertas
- [ ] `critique.py` dice ENTREGAR

## 8. APRENDER

- Qué se aprendió (y qué entradas de `knowledge/` se crearon o actualizaron).
- Métricas reales cuando existan (`tools/channel.py log`).
