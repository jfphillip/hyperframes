# LilPipeTv: sistema de producción de Shorts

Shorts de Minecraft en español para el canal LilPipeTv, hechos con HyperFrames. Cada video produce el video y conocimiento reutilizable. Todo se ejecuta desde esta carpeta.

## Al empezar

1. `python3 tools/kb.py search <tema>`: la memoria manda sobre la intuición. Las **preferencias del usuario** tienen prioridad (`kb.py search --type preferencia <tema>`).
2. `python3 tools/audit.py`: salud del sistema. El contenedor se borra entre sesiones: `python3 tools/mc_assets.py <proyecto>` recupera las texturas.
3. `INDEX.md` lista toda la memoria con una línea por entrada; abrir solo lo que haga falta.

## Reglas que no cambian sin el usuario

- Español, vertical 1080x1920, máximo 60 s, look de Minecraft real y **brillante** (`NoToneMapping`, sin viñeta).
- Voz "Pipe Español" en HeyGen (`knowledge/user-preferences/voz-pipe.md`).
- Temas desde la investigación y la skill del canal; los videos de referencia del usuario son solo de estilo.
- Texturas de Minecraft, MP4, WAV y MP3 nunca a git (EULA de Mojang y tamaño).
- No publicar, gastar dinero, instalar dependencias sensibles ni tocar credenciales, permisos o configuración del entorno sin aprobación.
- No inventar métricas ni resultados de pruebas. Distinguir hecho, observación, hipótesis y preferencia.

## Ciclo obligatorio (`system/ciclo.md`)

INVESTIGAR → PLANIFICAR → CREAR → EVALUAR → CRITICAR → MEJORAR → VALIDAR → APRENDER. Un render no es un video terminado: hace falta `review.py` PASA, `critique.py` ENTREGAR y lo aprendido guardado.

## Skills (en `.claude/skills/`)

| Skill            | Para                                               |
| ---------------- | -------------------------------------------------- |
| `/lp-research`   | Outliers del nicho y del canal contra su mediana   |
| `/lp-ideas`      | Ideas puntuadas con evidencia                      |
| `/lp-edit`       | Producir un Short con el ciclo completo            |
| `/lp-critique`   | 5 críticos, 0-100, evidencia obligatoria           |
| `/lp-learn`      | Guardar aprendizaje, feedback y métricas           |
| `/lp-benchmark`  | Comparar versiones o con referencias               |
| `/lp-experiment` | Experimentos de una variable                       |
| `/lp-analytics`  | Leer rendimiento real sin sacar reglas de un video |
| `/lp-evolve`     | Mejorar el sistema de forma segura                 |
| `/lp-audit`      | Auditoría del sistema                              |

## Mapa

| Ruta          | Qué                                                                                                                                                                              |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `system/`     | Protocolos: ciclo, investigación, ideas, retención, crítica (`rubrica.json`), puertas (`gates.json`), aprendizaje, evolución, QA                                                 |
| `knowledge/`  | Conocimiento por tema, una idea por archivo con tipo y confianza                                                                                                                 |
| `learning/`   | Registros de proyectos, feedback, métricas, investigaciones, experimentos, log de mejoras, evaluaciones                                                                          |
| `library/`    | Motor (`engine/`), SFX (`sound-design/sfxlib.py`), plantilla y presets: lo que un video nuevo reutiliza                                                                          |
| `tools/`      | `kb.py`, `channel.py`, `review.py`, `critique.py`, `mc_assets.py`, `new_project.py`, `audit.py`, `hdr_to_sdr.py` (tomas del iPhone con su color real); pruebas en `tools/tests/` |
| `<proyecto>/` | Un video por carpeta (`index.html`, `lib/`, `brief.md`, `review/`)                                                                                                               |
| `scripts/`    | SFX de proyectos anteriores (históricos; los nuevos usan `sfxlib.py`)                                                                                                            |

Pruebas del sistema: `python3 -m unittest discover -s tools/tests`.
