# Protocolo de investigación competitiva

## Qué se mide

- **Outlier = vistas del video / mediana del propio canal** (últimos 60 Shorts). Nunca vistas absolutas: 2 M en un canal de mediana 1 M es menos señal que 76 K en uno de 32 K.
- Umbral de señal: 2x la mediana o más. 5x o más es un patrón fuerte que vale la pena desarmar.
- Un solo outlier es una pista; el mismo patrón en 3 videos o 2 canales es una observación.

## Cómo

1. `python3 tools/channel.py snapshot @Canal` para cada canal relevante (guarda un JSON fechado en `learning/performance-metrics/`).
2. `python3 tools/channel.py outliers @A @B @C --min 2` escribe la tabla en `learning/research-history/<fecha>-outliers-shorts.md` con fuente y limitaciones.
3. Para los outliers: leer títulos y comentarios públicos (yt-dlp `--write-comments`, sin bajar el video). Del video en sí solo se analiza lo que el usuario sube como grabación de pantalla.
4. Desarmar el patrón (ingeniería inversa, abajo) y guardar el resultado como entrada en `knowledge/competitor-analysis/` o `knowledge/viral-patterns/`.

## Reglas de honestidad

- Cada dato lleva fuente, fecha de consulta y limitaciones. Las vistas públicas están redondeadas y los títulos pueden salir traducidos.
- No se inventan métricas privadas (retención, CTR, "viewed vs swiped") de otros canales. Las del canal propio solo vienen del usuario.
- No se dice que se vio un video que no se pudo ver. YouTube bloquea la descarga desde la nube (403); no se evade esa protección.
- Los temas salen de la investigación y de la skill del canal, no de los videos de referencia: las referencias del usuario son de estilo visual.

## Ingeniería inversa sin copiar

De un video exitoso se extrae la **estructura** (situación, gancho, ritmo, giro, remate, por qué se comenta), nunca:

- el guion literal, la voz, la música, ni recursos con derechos;
- la identidad visual reconocible de otro creador (logo, personaje, paleta de marca, tipografía propia).

Plantilla de la entrada: qué hace el video por tiempos, qué deseo o dolor toca, qué es transferible a LilPipeTv, qué no se puede usar y por qué.

## Cadencia

- Snapshot del canal propio: antes de cada video si el último tiene más de 30 días; siempre una semana después de publicar.
- Outliers del nicho: una vez al mes o cuando se agoten las ideas puntuadas.
