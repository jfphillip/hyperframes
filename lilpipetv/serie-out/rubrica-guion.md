# Rúbrica de guiones de la serie OUT!

Pedido de Pipe (9-12-2026): **ningún guion se aprueba sin la mejor puntuación posible**, y el gancho se cambia si hace falta. Esta rúbrica es la puerta: un guion se entrega solo con **100/100 en papel**. Lo que solo se puede comprobar con la grabación (números reales, que el muñeco reaparezca, la voz) se vuelve a revisar en la edición con `tools/review.py` y `/lp-critique`.

## De dónde sale cada criterio

| Fuente                                            | Qué aporta                                                                                        |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Skill `ganchos-pregunta` (la de Pipe)             | La pregunta que el espectador no se hacía, abierta todo el video, pago visual al final, loop      |
| Skills `yt-script` (dos versiones, iguales)       | Los primeros 15 s confirman el título, abren una pregunta y prometen la respuesta; un solo pedido |
| `system/retencion.md`                             | Fotograma 0 con el conflicto, nada de más de 2 s de contexto antes del conflicto, sin despedida   |
| `system/rubrica.json` (crítico de retención)      | Primer fotograma, gancho en 3 s, escalada, sin tiempo muerto, cierre                              |
| `serie-out/README.md`                             | Las 4 cosas (quién, qué, para qué, dónde va), resumen de una frase desde el Día 2, nada inventado |
| `knowledge/platform-strategies/tiktok-alcance.md` | Hipótesis: episodios de 20-35 s se terminan y repiten más; comentar sube la interacción           |

`yt-retention`, `lp-analytics` y `lp-benchmark` necesitan métricas o un video ya hecho: se usan cuando haya analítica de TikTok.

## Los 10 criterios (10 puntos cada uno)

| #   | Criterio             | 10 puntos cuando…                                                                                                   |
| --- | -------------------- | ------------------------------------------------------------------------------------------------------------------- |
| 1   | Fotograma 0          | Muestra el conflicto en curso y una pregunta de máximo 6 palabras; se entiende sin sonido                           |
| 2   | Pregunta hablada     | Se abre en la primera frase, en el segundo 0. Nada de título de la serie ni saludo antes (desde el 10-12-2026)      |
| 3   | Pregunta no obvia    | Es una pregunta que el espectador no se hacía y no se responde hasta el final                                       |
| 4   | Pago visual al final | La respuesta se ve (no se cuenta) y llega al final, no a la mitad                                                   |
| 5   | Escalada             | Cada bloque trae información o tensión nueva; hay una segunda pregunta a la mitad que sale de lo que pasó de verdad |
| 6   | Contexto para nuevos | Una sola frase, y después de abrir la pregunta                                                                      |
| 7   | Las 4 cosas          | Quién, qué (OUT!, Claude), para qué ($1.000, 2 de enero) y dónde va quedan claras, por voz o en pantalla            |
| 8   | Genuino y en su voz  | Nada inventado (todo número es real o un espacio para llenar), frases cortas como habla Pipe en el Día 1            |
| 9   | Cierre               | Termina en el pago; ningún pedido hablado después; el último fotograma lleva al primero (loop)                      |
| 10  | Duración             | 30-40 s ya editado, sin frases que sobren                                                                           |

**Medidor de ganchos** (`hookscore.py` de `yt-script`): se reporta, pero no entra en la nota. Califica palabras en inglés ("you", "why", "fail"), así que se usa una traducción **fiel** y solo para comparar ganchos entre sí. Su propia nota dice que casi no distingue los éxitos de un creador de sus fracasos.

## Errores que no se repiten

- **9-12-2026, Día 2 v2**: se reportó un 66 en el medidor traduciendo "si no puedes" como "until", una palabra que el medidor premia. Traducido fiel daba 53. Desde ahora la traducción es literal y la nota del medidor nunca decide sola.
- **Día 2 v1 y v2**: tres frases de resumen para nuevos, cuando la biblia dice una desde el Día 2.
- **Día 2 v1 y v2**: el pago llegaba a la mitad y después venían 10-12 s de cola con pedidos. El pago va al final.
- **Día 2 v1**: dos pedidos (TESTER y la votación). Un solo pedido, y mejor si es la misma pregunta del gancho.
- **Día 2 v3**: en papel la pregunta iba "en el segundo 4". En la edición llegó a los 13,5 s, porque antes iba una frase entera ("Si la IA no logra esto…"). Desde el Día 3 la pregunta es la frase que sigue al título, sin nada entre los dos.
- **Día 2 (feedback de Pipe al editar)**: demasiado texto arriba, una cola de 2,6 s sin voz y una foto fija al inicio. Los guiones planean un solo texto arriba a la vez, de 3 s o más, terminan con la voz y muestran el juego en movimiento desde el fotograma 0.
- **Día 1 v1 y Día 2 (10-12-2026)**: no se hicieron virales. Los dos abrían con el título de la serie, que el medidor clasifica como "un resumen, no un gancho" (35). Desde ahora el gancho va en el segundo 0 y el video se entiende sin haber visto los anteriores.
