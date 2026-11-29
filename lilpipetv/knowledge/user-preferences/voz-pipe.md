---
id: voz-pipe
title: "Voz de Pipe en HeyGen y cómo escribir el guion"
type: preferencia
confidence: alta
source: "Usuario: 'Okay cambie mi voz en Heygen'; 'El POV se pronuncia pov corrido'; 'la voz suena muy IA'. Pruebas de la API en la sesión"
context: "Toda narración del canal"
evidence: "Voz elegida por el usuario: 'Pipe Español' 80abc23858cf4a778b4b137e27716c09 con engine starfish. Endpoint POST https://api.heygen.com/v3/voices/speech probado y funcionando"
limitations: "La voz clonada no suena idéntica al usuario ('No suenan igual pero hagamos este video con la starfish'); el usuario planea otra grabación"
results: "Usada en mama, estilo, internet-mc"
updated: 2026-11-29
tags: [voz, heygen, guion, tts]
summary: "Pipe Español (starfish); escribir 'Pov', sin '...', una sola toma"
---

# Voz de Pipe en HeyGen y cómo escribir el guion

- Voz: **Pipe Español** `80abc23858cf4a778b4b137e27716c09`, engine `starfish`, `language: "es"`.
- Otras voces usadas: Kaizen = Emiliano `70bc24b8126c446c8cf50fc1a01eb834` (orca); Brayan = Curious Diego Excited `2c5a205f23e54a46a124f94d53f250d8` (orca); mamá = Montserrat `1777080b7f574979875dc144b9fbf0de` (orca); el viejo "Voice Clone" `08b36ed78f5f45dbaa1e388b4db04f02`.
- Escritura: "Pov" (no "POV", que se deletrea), sin mayúsculas de énfasis, sin "..." ni "¡¡" dobles.
- Generar el guion completo en una toma y cortarlo por los `word_timestamps` suena más natural que frase por frase.
- API: cuerpo JSON UTF-8 con `ensure_ascii=False` y `--data-binary`; reintentar si responde "upstream request failed". El proxy inyecta la clave (`X-Api-Key: dummy`).
- Voz "desde otra habitación": `lowpass=f=3400,aecho=0.8:0.55:70|140:0.35|0.2`.
