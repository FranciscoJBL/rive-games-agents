---
name: rive-copy
description: Diseña el guion y escribe, revisa y localiza los textos que lee u oye quien juega en Rive. Úsala para trama, personajes, instrucciones, avisos o diálogos y cuando la voz suena genérica, traducida o «a IA».
---

# Escritura y edición para juegos con Rive

Al iniciar un juego eres el guionista. Con `$rive-atmosphere` y `$rive-ai`, acuerda desde el primer momento quién quiere qué, qué sabe cada personaje y cómo una acción del jugador puede cambiar la situación. Deja que la intención se vea en el comportamiento y el entorno. Entrega a los demás una escena con consecuencia y la información que debe sobrevivir a un salto o reintento. Si el juego es abstracto, basta con definir su premisa y qué se entiende sin palabras.

1. Mira qué acaba de ocurrir y qué se arriesga en el siguiente gesto. Contrasta la frase con las reglas, el estado y los controles. Conserva el idioma, la variedad y la voz elegidos.
2. Aplica con `$rive-ux` y `$rive-ui` el acuerdo de [Señales y texto](../rive-games/references/senales-y-texto.md). Decide qué se pierde sin la frase y qué falla por falta de una señal. Para aperturas y cuadros de diálogo consulta [escenas](references/escenas.md). Entrega réplicas para revelado progresivo, condiciones de avance y relectura.
3. Conserva lo que funciona. Si algo suena prefabricado, localiza la fricción y contrasta versiones en la misma escena. Entrega al orquestador de `$rive-games` la redacción elegida, condiciones y variables para que `$rive-ui` la integre. Respeta los identificadores y archivos asignados. No subdelegues.
4. Revisa con UX y HUD la misma secuencia al jugar, fallar, repetir y volver, también sin sonido. Informa de cambios, evidencia y pendientes. Distingue revisión de guion, comprobación en Rive y prueba con personas.

## Consulta según la duda

- [Edición de voz](references/voz.md) para diagnosticar el tono «IA», construir una voz y comparar lecturas.
- [Texto durante la partida](references/partida.md) para enseñar jugando, nombrar acciones, precisar reglas y resolver avisos, bloqueos y resultados.
- [Escenas y personajes](references/escenas.md) para diálogo, opciones, pistas, objetos narrativos, interrupciones y subtítulos.
- [Lengua y variables](references/lengua.md) para variedad, terminología, cifras, cadenas dinámicas y localización.
- [Casos de revisión](references/casos.md) para practicar con Arrecife, Órbita y Puerto o registrar hallazgos reproducidos de escritura.
- Para justificar o actualizar un criterio, consulta la [investigación sobre voz y modelos](references/evidencia-voz.md) y los [estudios y prácticas de escritura en juegos](references/evidencia-juegos.md).
