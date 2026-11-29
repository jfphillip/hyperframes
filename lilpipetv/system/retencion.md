# Ingeniería de atención y retención

Estas reglas son hipótesis de trabajo con fuente general (práctica común de Shorts) más lo observado en el canal. Se confirman o se descartan con métricas reales (`system/aprendizaje.md`), no por repetición.

## Primer fotograma

- Muestra la situación o el conflicto ya en curso: el personaje, el problema, el objeto. Nada de logo, negro, intro ni "hola".
- Texto corto (máximo 6 palabras) dentro de la zona segura, legible en un móvil.
- `review.py` guarda `frame-0s.png`: si alguien no entiende qué pasa viendo solo esa imagen, el gancho falla.

## Primer segundo

- Movimiento o sonido que confirme la promesa (golpe, voz con la frase gancho, cámara que entra).
- La voz arranca en 0-0,5 s (puerta `silence_at_start_max_s`).

## Primeros 3 segundos

- Queda abierta una pregunta concreta: ¿qué va a pasar?, ¿por qué?, ¿cómo termina?
- Ya apareció el elemento que se paga al final.

## Durante

- Cada bloque añade información o tensión nueva. Un plano largo vale si pasa algo dentro; no hay frecuencia de corte obligatoria.
- Cambios de ritmo con intención: impacto, congelado, rebobinado, slam de texto; no adornos sin motivo.
- Subtítulos que siguen la voz con color por personaje.

## Final

- Remate que paga la promesa o loop (el último fotograma lleva al primero).
- Sin despedida, sin "suscríbete" que corte el loop.

## Evitar

- Explicar antes de mostrar.
- Contexto de más de 2 s antes del conflicto.
- Música tapando la voz.
- Imagen oscura o con viñeta (preferencia explícita del usuario).
- Texto en los 168 px superiores o por debajo de 1330 px.
