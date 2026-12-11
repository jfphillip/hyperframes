# OUT! Día 1, versión 2 (TikTok, gancho primero)

- **Guion**: `serie-out/dia-01.md` (v2, 100/100).
- **Material**:
  - La toma nueva `IMG_7749.mov` (iPhone, HDR HLG, 86 s, en el escritorio). Se usó la última versión de cada frase repetida.
  - Las grabaciones de pantalla del Día 1 (`studio_vacio`, `pantalla_celular`, `codigo`, `plataforma`, `reaccion`).
- **Luz**: sin filtros de color. El HDR se pasa a SDR con un tone map (`zscale` + `tonemap=mobius`). Sin ese paso la imagen sale gris y opaca, que es lo que Pipe vio. Comando en `learning/project-reviews/out-d01b.md`.
- **Rehacer**: `python3 sfx.py && python3 build.py`, luego `npx --yes hyperframes@0.8.220 render -o renders/out-d01b-v1-raw.mp4` y la cadena de voz más fuerte de la serie.
