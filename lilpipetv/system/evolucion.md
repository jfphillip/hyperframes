# Evolución segura de skills, herramientas y reglas

## Cuándo se cambia algo

Solo con una razón registrada: un fallo observado, feedback del usuario, una métrica, o una auditoría. No se cambian instrucciones fundamentales por opinión propia.

## Pasos

1. **Justificar**: qué problema, con qué evidencia (enlace a la entrada, al registro o al feedback).
2. **Preservar**: lo que funciona sigue funcionando. Los proyectos antiguos no se reescriben; la biblioteca nueva convive con los scripts viejos.
3. **Probar**: el cambio tiene una prueba (`python3 -m unittest discover -s tools/tests`) o una comprobación manual descrita.
4. **Comparar**: antes y después (p. ej. `review.py compare`, o la misma prueba con la versión anterior).
5. **Revertir**: todo está en git; el cambio va en un commit propio para poder deshacerlo.
6. **Registrar**: entrada en `learning/improvement-log/LOG.md` con fecha, qué, por qué, cómo se probó y estado.

## Estados

- **experimental**: en prueba, se usa con aviso. Se anota como tal en el LOG y en la skill.
- **confirmado**: funcionó en al menos 2 producciones o lo validó el usuario.

## Límites

- No se tocan credenciales, permisos, políticas de seguridad, `.claude/settings.json` ni la configuración del entorno sin autorización del usuario.
- No se publica contenido, no se gasta dinero, no se instalan dependencias sensibles ni se hacen acciones externas irreversibles sin aprobación.
- `skills/` en la raíz es el catálogo público del producto HyperFrames: las skills del canal viven en `.claude/skills/lp-*`.
- Los umbrales de `system/gates.json` y `system/rubrica.json` solo cambian con evidencia anotada en el LOG.
