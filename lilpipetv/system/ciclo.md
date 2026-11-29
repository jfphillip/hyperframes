# Ciclo obligatorio de producción

INVESTIGAR → PLANIFICAR → CREAR → EVALUAR → CRITICAR → MEJORAR → VALIDAR → APRENDER

Un video no está terminado porque renderizó. Está terminado cuando pasó VALIDAR y dejó lo aprendido en la memoria. Cada video produce dos cosas: el contenido y conocimiento reutilizable.

El arranque es `python3 tools/new_project.py <nombre> --title "..." --duration N --format cine|pov`: crea el proyecto, su `brief.md` y su registro en `learning/project-reviews/<nombre>.md`.

## 1. INVESTIGAR

Antes:

- [ ] `python3 tools/kb.py search <tema>` y `kb.py search <formato>`: leer las entradas que salgan, sobre todo preferencias del usuario y experimentos fallidos.
- [ ] Mirar el último snapshot del canal en `learning/performance-metrics/` (si tiene más de 30 días, hacer uno nuevo con `tools/channel.py snapshot @LilPipeTv`).

Durante (protocolo completo en `system/investigacion.md`):

- [ ] Evidencia del tema medida contra la mediana de cada canal, con fuente y fecha.
- [ ] Deseo o dolor del público con cita textual si existe.

Después:

- [ ] Sección INVESTIGAR del `brief.md` llena, incluidas las limitaciones.
- [ ] Hallazgos nuevos guardados en `learning/research-history/`.

## 2. PLANIFICAR

- [ ] La idea pasó el motor de ideas (`system/ideas.md`) con 70/100 o más, o el usuario la pidió explícitamente (sus instrucciones mandan; si la idea es floja, se dice por qué una vez y se hace lo mejor posible).
- [ ] Gancho definido para el fotograma 0, el segundo 1 y el segundo 3 (`system/retencion.md`).
- [ ] Guion de voz escrito con las reglas de voz (`knowledge/user-preferences/voz-pipe.md`).
- [ ] Lista de componentes que se reutilizan de `library/` y de los que se crean nuevos.
- [ ] Si el video prueba algo nuevo, experimento abierto en `learning/experiments/`.

## 3. CREAR

- [ ] Partir de la plantilla y de `library/engine`; no copiar a mano código de otro proyecto si ya está en la biblioteca.
- [ ] Texturas con `tools/mc_assets.py <proyecto>` (nunca a git).
- [ ] SFX con `library/sound-design/sfxlib.py`.
- [ ] Composición: `npx hyperframes lint` sin errores tras cada cambio grande.
- [ ] Revisar fotogramas clave con `npx hyperframes snapshot --at ...` antes del render completo (el render cuesta ~1 s por fotograma en CPU).

## 4. EVALUAR (objetivo)

- [ ] Render y mezcla final (`loudnorm=I=-14:TP=-1.5`).
- [ ] `python3 tools/review.py <video.mp4> --project <nombre>`: puertas en `system/gates.json`.
- [ ] Ver la hoja de contactos y los fotogramas de 0 s, 1 s y 3 s que genera.

## 5. CRITICAR

- [ ] `python3 tools/critique.py template <nombre>` y llenar los 25 criterios con evidencia observable (`system/critica.md`).
- [ ] `python3 tools/critique.py score <nombre>/review/critica-r1.json`.

## 6. MEJORAR

- [ ] Arreglar primero lo de menor puntuación. Máximo 3 rondas; en la tercera sin ENTREGAR, el veredicto es REPENSAR: cambiar la idea o consultar al usuario con los riesgos por escrito.

## 7. VALIDAR

- [ ] `review.py` PASA, `critique.py` dice ENTREGAR, `hyperframes lint` sin errores.
- [ ] Entregar el MP4 al usuario con: qué es, duración, decisiones, riesgos conocidos.

## 8. APRENDER

- [ ] Completar el registro del proyecto (`learning/project-reviews/<nombre>.md`).
- [ ] Crear o actualizar entradas de `knowledge/` con lo aprendido (tipo y confianza correctos, `system/aprendizaje.md`).
- [ ] Anotar en `learning/feedback/` lo que diga el usuario, textual y con fecha.
- [ ] Cuando haya métricas: `tools/channel.py log <nombre> --video <id> views=...`.
- [ ] `python3 tools/kb.py index` y `python3 tools/audit.py`.
