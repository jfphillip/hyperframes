---
id: eval-skills-2026-11-29
title: "Evaluación de las skills y herramientas disponibles"
type: registro
confidence: media
source: "Auditoría del 2026-11-29: repo, .claude/skills y skills sincronizadas del usuario"
context: "Diseño del sistema de producción"
evidence: "Uso real durante la sesión de octubre-noviembre 2026"
limitations: "Evaluación cualitativa; no hay métricas de cada skill"
results: "Se reutilizan; el sistema nuevo las enruta en vez de reemplazarlas"
updated: 2026-11-29
tags: [skills, auditoria, herramientas]
summary: "Qué skill usar para qué, y qué hueco cubren las skills lp-*"
---

# Evaluación de skills y herramientas disponibles

| Skill / herramienta                                                                     | Para qué sirve aquí                                             | Uso en el sistema                                                                   |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `/hyperframes`, `/hyperframes-cli` (repo `skills/`)                                     | Contrato de composición, CLI (lint, check, snapshot, render)    | CREAR y VALIDAR. No se modifican: son el catálogo público del producto              |
| `/hyperframes-registry`                                                                 | Bloques listos (transiciones, títulos, captions)                | Antes de construir a mano un recurso de UI o transición                             |
| `/media-use`                                                                            | Voz, música y SFX con HeyGen                                    | Voz Pipe Español y música                                                           |
| `motion-doctrine`, `cut-the-curve`, `seam-craft`, `captions-overlay` (`.claude/skills`) | Doctrina de movimiento y transiciones del equipo de HyperFrames | Referencia de movimiento; pensadas para videos de lanzamiento, aplicar con criterio |
| `video-perfecto-youtube` (sincronizada del usuario)                                     | Idea, título, miniatura, hook y guion con investigación         | INVESTIGAR y PLANIFICAR: es "la skill" que el usuario nombra para sacar temas       |
| `ganchos-pregunta`, `yt-script`                                                         | Ganchos y guiones                                               | PLANIFICAR                                                                          |
| `youtube-agent:yt-viral`, `yt-retention`, `yt-package`                                  | Outliers, lectura de retención exportada, título + miniatura    | `lp-research`, `lp-analytics`                                                       |
| `deep-research`                                                                         | Investigación amplia con subagentes                             | Investigaciones de nicho largas                                                     |
| `skill-creator`                                                                         | Crear y evaluar skills                                          | `lp-evolve`                                                                         |

## Huecos que no cubría nada

- Memoria persistente propia del canal con tipos de conocimiento y confianza → `kb.py` + `knowledge/`.
- Medición objetiva del video renderizado (brillo, volumen, cortes, primeros fotogramas) → `review.py`.
- Crítica con rúbrica y evidencia obligatoria → `critique.py`.
- Recuperar texturas tras reiniciar el contenedor → `mc_assets.py`.
- Snapshots fechados del canal y métricas por proyecto → `channel.py`.

## Redundancias detectadas

- Librería de SFX copiada en `scripts/sfx2.py` … `sfx10.py` → unificada en `library/sound-design/sfxlib.py` (los scripts viejos se conservan).
- Motor copiado en cada proyecto (8 copias de three r160 y 3 de otra versión) → `library/engine` como fuente para proyectos nuevos.
