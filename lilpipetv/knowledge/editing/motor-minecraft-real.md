---
id: motor-minecraft-real
title: "Motor de render con texturas reales de Minecraft"
type: hecho
confidence: alta
source: "Construido y probado en internet-mc, estilo, mama y la plantilla short-mc (noviembre 2026)"
context: "Cualquier video con look de Minecraft"
evidence: "Render de la plantilla 2026-11-29: 4 s en 35 s, texturas reales correctas en la hoja de contactos; mc_assets.py verificó el sha1 del jar y extrajo 90 texturas"
limitations: "Las texturas no pueden ir a git (EULA de Mojang); el contenedor se borra entre sesiones y hay que volver a extraerlas"
results: "Base de todos los videos desde internet-mc"
updated: 2026-11-29
tags: [motor, three, texturas, minecraft, render]
summary: "library/engine/mc.js + tools/mc_assets.py: bloques, jugador 64x64, fuente del juego, GUI"
---

# Motor de render con texturas reales de Minecraft

- Código: `library/engine/mc.js` (`blockMaterials`, `Blocks` con InstancedMesh, `makePlayer`, `makeArm`, `paintSkin`, `drawText`, `lavaFrame`, `hash`) + `fontmap.js` + `post/` (three r160).
- Texturas: `python3 tools/mc_assets.py <proyecto>` descarga el jar oficial de la versión del usuario (26.4-snapshot-8, sha1 20d822c9...), lo verifica y copia solo lo usado a `<proyecto>/assets/mc/` (ignorado por git).
- Detalles: la hierba y las hojas son grises en el jar → tintar `#91bd59` / `#77ab2f`; la lava es una tira de 20 fotogramas; la fuente no trae ¡ ni ¿.
