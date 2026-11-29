# Memoria y aprendizaje

## Dónde va cada cosa

| Carpeta                           | Qué guarda                                                                |
| --------------------------------- | ------------------------------------------------------------------------- |
| `knowledge/<tema>/`               | Conocimiento reutilizable: una idea por archivo, con tipo y confianza     |
| `learning/project-reviews/`       | Un registro por video: ciclo, crítica, resultado                          |
| `learning/feedback/`              | Lo que dijo el usuario, textual y con fecha                               |
| `learning/performance-metrics/`   | Snapshots públicos (JSON) y métricas de Studio por proyecto (`projects/`) |
| `learning/research-history/`      | Informes de investigación fechados                                        |
| `learning/experiments/`           | Experimentos con hipótesis, variable, métrica y estado                    |
| `learning/improvement-log/LOG.md` | Cambios al sistema, con fecha y motivo                                    |
| `learning/skill-evaluations/`     | Auditorías y evaluaciones de skills y herramientas                        |
| `INDEX.md`                        | Índice central generado (`kb.py index`)                                   |

## Tipos de entrada

- **hecho**: verificado con una prueba o fuente primaria (p. ej. un ID de voz que funciona, una medición).
- **observacion**: visto en datos reales, pero sin aislar la causa (p. ej. "las historias de ficción quedaron bajo la mediana").
- **hipotesis**: idea razonable sin probar todavía en este canal.
- **preferencia**: lo que el usuario pidió o rechazó. Manda sobre las hipótesis.
- **registro** / **experimento**: solo en `learning/`.

Confianza: alta, media o baja. Todo lleva fuente, contexto, evidencia, limitaciones, resultados y fecha.

## Reglas para aprender de métricas

- Solo métricas disponibles: vistas públicas (snapshots) y lo que el usuario comparta de Studio. Nunca se estiman las que faltan.
- Un video no hace una regla. Una hipótesis pasa a observación con 3 videos en la misma dirección; a hecho, cuando un experimento con una sola variable cambiada lo confirma.
- Comparar contra la mediana del canal en la misma fecha, no contra el mejor video.
- Si el resultado contradice una entrada, se actualiza la entrada (bajar confianza o cambiar tipo) y se anota en `results`; no se borra la historia.
- `channel.py report` dice "insuficiente" con menos de 3 videos por formato.

## Recuperación en sesiones futuras

1. El punto de entrada es `lilpipetv/CLAUDE.md`.
2. `python3 tools/kb.py search <palabras>` busca en todas las entradas y ordena por relevancia y confianza; `--type preferencia` filtra.
3. `INDEX.md` lista todo con su resumen de una línea, para leer solo lo necesario.
