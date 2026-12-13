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
