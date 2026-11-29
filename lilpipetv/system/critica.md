# Autocrítica con 5 críticos

La rúbrica está en `system/rubrica.json`: crítico creativo, de retención, audiovisual, de estrategia y técnico; 5 criterios cada uno, de 0 a 20 puntos.

## Cómo se puntúa

1. Primero la evidencia objetiva: `tools/review.py` (números, fotogramas, hoja de contactos). Mirar las imágenes, no solo los números.
2. `python3 tools/critique.py template <proyecto>` crea `<proyecto>/review/critica-r1.json`.
3. Cada criterio: `score` (0, 10, 20 son las anclas; los intermedios se justifican), `evidence` y `fix` si la nota es menor de 16.
4. La evidencia tiene que ser observable: un tiempo (`t=2.4 s`), un archivo (`frame-0s.png`), una métrica (`-14.2 LUFS`), una cita del usuario o una entrada de memoria. El script rechaza la evidencia vacía y las predicciones ("se hará viral").
5. `python3 tools/critique.py score <archivo>`: ENTREGAR, MEJORAR o REPENSAR.

## Umbrales

- Cada crítico ≥ 70, media ≥ 80, técnico ≥ 85, y las puertas `fail` de `review.py` pasan.
- Máximo 3 rondas. Si en la tercera no se llega, REPENSAR: cambiar la idea o enseñar el video al usuario con los problemas por escrito, nunca entregarlo como bueno.

## Honestidad

- Las notas valoran lo que el video hace, no lo que podría lograr en vistas.
- El que creó el video tiende a inflarse la nota: el crítico de retención se pone en el lugar de alguien que no sabe nada y está pasando videos.
- La nota final se guarda en el registro del proyecto, y más tarde se compara con las métricas reales para calibrar la rúbrica (`system/aprendizaje.md`).
