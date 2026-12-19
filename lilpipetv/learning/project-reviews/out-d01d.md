---
id: out-d01d
title: "OUT! Día 1 'destruir amistades' (plan reenviado por Pipe el 13-12-2026)"
type: registro
confidence: media
source: "Sesión del 2026-12-13"
context: "Serie OUT! en TikTok; último experimento de Día 1 antes de seguir con el Día 2"
evidence: "lint 0 errores; check pasa; snapshots y fotogramas del render revisados; review.py falla solo por LUFS (excepción de Pipe)"
limitations: "Sin métricas todavía; solo tres empujones grabados, se reutilizan con otros encuadres"
results: "Entregado: 24,0 s, 19,1 Mbps, -12,0 LUFS, 17 planos"
updated: 2026-12-13
tags: [out, roblox, tiktok, dia1, amistades, gancho]
summary: "Día 1 con el juego como protagonista: DESTRUYE AMISTADES desde el frame 0, reglas que se encienden, $20 a una IA, intentos con ERROR, ¡mira esto! con plano cerrado, meta y fecha, ¿a quién empujarías?"
---

# out-d01d: OUT! Día 1 "destruir amistades"

## Hecho (13-12-2026)

- Plan reenviado por Pipe: un último Día 1 con el juego como protagonista (`serie-out/dia-01-v4-amistades.md`). Toma IMG_7798: guion completo de corrido con pausas entre frases, 53 s; cortada por tramos de voz (16 tramos) a 1,1x, queda en 24,0 s (el plan pedía 20-23 s). `silencedetect` no encuentra silencios.
- La toma viene en HDR (HLG) del iPhone: se pasó con `tools/hdr_to_sdr.py` sin tocar el color (preferencia de Pipe).
- Solo hay tres empujones grabados. Se repartieron para no repetir el mismo plano: lento en el frame 0, el débil en "empuja", plano cerrado lento del otro en "al vacío", el que funciona en "¡mira esto!" con un plano cerrado nuevo de la grabación cruda de Studio, y Codex que vuelve "MUY enojado" y cae otra vez en "empujarías".
- Textos de arriba: uno a la vez y en pantalla 3 s o más, aunque el plan traía textos de 1 s. ERROR y ¡FUNCIONA! van como sellos sobre el juego.
- Render a 20 Mbps: 24,0 s, 19,1 Mbps, -12,0 LUFS, pico -2,5 dBTP, 17 planos (media 1,41 s, el más largo 5,1 s: Codex vuelve y lo empujan, es acción).
- `review.py`: falla por LUFS (excepción de Pipe). Aviso de bordes 0,677 (viñeta si < 0,7): es la habitación de la toma, sin efecto agregado; no se aclara porque Pipe pide el color original.
- Fotogramas del render revisados. ¡FUNCIONA! entra desde 2,2x y en los primeros 0,14 s se sale del cuadro (transitorio).

## Pendiente

- Métricas a las 24 y 48 h contra el "Nuevo Día 1" (quedarse viendo, porcentaje reproducido, compartidos, comentarios, seguidores).

## v2 (feedback de Pipe del 14-12-2026)

- "La parte de Mi reto la repito dos veces": en la toma dice "Mi reto es ganar." (fuente 40,2 s), para y repite "Mi reto es ganar mil dólares" (41,8 s). La transcripción del corte completo juntó las dos frases en una, por eso pasó. `make_voice.py` tiene ahora `SKIP` para cortar arranques en falso; se quitó el primero. Voz: 24,0 → 22,9 s (dentro de los 20-23 s del plan).
- Lección: transcribir cada tramo por separado cuando una frase se ve demasiado lenta en la transcripción del corte completo (aquí "mi reto es ganar mil dólares" ocupaba 2 s). Whisper pega las repeticiones.
- `words.json` conserva los mismos índices que la v1 para que `build.py` no cambie: se separaron "Ydespués" y "marzo.¿A", que la transcripción había juntado. META entra en "esto" + 0,25 s para seguir 3 s en pantalla.
- Render v2: 23,0 s, 19,4 Mbps, -12,0 LUFS, pico -2,4 dBTP, 17 planos (media 1,35 s, el más largo 4,2 s). `review.py` falla solo por LUFS (excepción de Pipe); aviso de bordes 0,645 por la habitación de la toma (sin efecto agregado). Transcribí el render en esa parte: "Mira esto, mi reto es ganar mil dólares con este juego antes del 31", una sola vez.

## v3 (crítica de un revisor que reenvió Pipe el 14-12-2026, 9,2/10)

1. **Menos IA y código:** quedan 1,06 s del celular con la IA; se quitó el chat con código. "Para que me ayudara. Y después de varios intentos" ahora son tres intentos fallidos con ERROR (0,68 s cada uno) y la frustración.
2. **Encuadre:** el zoom de 1,2 cortaba el botón EMPUJAR y los nombres; la toma del Día 2 ya viene recortada y el botón toca el borde. Ahora el juego va sin zoom y las bandas borrosas quedan tapadas con franjas oscuras (#0d1b2a, el fondo de la repetición). El texto de arriba queda sobre fondo limpio.
3. **Menos texto repetido:** sin subtítulos donde el texto de arriba dice lo mismo: las reglas, "le pagué 20 dólares a una IA" y la pregunta final. Los grupos de subtítulos se arman después de quitar esas palabras; si no, "inteligencia artificial para que" seguía saliendo.

- **No hecho:** el empujón final "más espectacular desde otro ángulo" necesita una grabación nueva de Pipe; con tres empujones grabados no se puede.
- `check`: el ERROR sobre el juego salía como "texto tapado" (falso positivo con el video debajo); se marcó como superposición permitida.
- Fotogramas del render revisados: sin zoom, el "¡PUM!" del propio juego sube por encima del texto "¿A QUIÉN EMPUJARÍAS?" en el empujón final (antes el zoom lo sacaba del cuadro). El texto sale en "empujarías" + 0,1 s (queda 2,0 s, menos de los 3 s de la regla de Pipe; la pregunta sigue en la voz).
- Render v3: 23,0 s, 19,7 Mbps, -12,0 LUFS, pico -3,0 dBTP, 15 planos (media 1,53 s, el más largo 4,2 s); sin congelados, negro ni silencios. `review.py` falla solo por LUFS (excepción de Pipe). Avisos nuevos: bordes 0,499 y suelo de sombras 37,5. Los causan las franjas oscuras de diseño sobre las bandas borrosas, no la toma oscurecida.

## v4 (feedback de Pipe del 14-12-2026)

- "No me gustan las franjas en todo el video. Se corta la imagen y el formato es para celular." Las franjas oscuras de la v3 se quitaron. El juego llena 1080x1920: escala 1920/1400 sobre la zona nítida de los clips `d02_*`, sin bandas borrosas. Las repeticiones cercanas también van a pantalla completa (cover), sin marco.
- A lo ancho caben 787 de los 1080 px de origen. El recorte se elige por clip para que el jugador (a la izquierda) y Codex queden dentro. El extremo derecho del botón EMPUJAR queda fuera; de todas formas está bajo los botones de TikTok.
- Con el juego más grande, los globos y el ¡PUM! del juego suben hasta el texto de arriba. Ahora ese texto va sobre una tarjeta oscura redondeada. Probé bajar el juego 100 px, pero deja ver una banda borrosa fina arriba, así que no se usó.
- Preferencia guardada en `knowledge/user-preferences/pantalla-completa.md` (confianza media, una sola reacción).
- Render v4: 23,0 s, 19,5 Mbps, -12,0 LUFS, pico -3,0 dBTP, 16 planos (media 1,44 s, el más largo 4,2 s); sin congelados, negro ni silencios. Luminancia media 130,4, contra 112,6 en la v3. El aviso de sombras desapareció. Queda el aviso de bordes 0,675, que viene de la habitación de la toma. `review.py` falla solo por LUFS (excepción de Pipe). Fotogramas revisados: el juego llena la pantalla, el jugador y Codex quedan dentro y el texto de arriba se lee sobre su tarjeta.

## v5 (feedback de Pipe del 19-12-2026)

- "Corrige el color. Otra vez estás poniendo el color opaco, usa el color normal del iPhone del video." La toma (IMG_7798), las reacciones (IMG_7772) y la compu (IMG_7771) se pasaron de nuevo con `tools/hdr_to_sdr.py` en el modo nuevo por defecto, `iphone` (mobius, npl=203). El billete se queda con hable, que Pipe aprobó el 12-12. Los cortes no cambian.
- Evidencia: las tomas traen Dolby Vision 8.4 (el mapeo del iPhone). Renderizadas con él (libplacebo) salen con paredes blancas, cerca de mobius 203. Con hable salían grises. libplacebo no sirve aquí, porque con Vulkan por software dibuja franjas.
- Render v5: 23,0 s, -12,0 LUFS, pico -3,0 dBTP, 16 planos, luminancia media 131,7 (v4: 130,4; la cara y las paredes son lo que cambia). `review.py` falla solo por LUFS (excepción de Pipe).
