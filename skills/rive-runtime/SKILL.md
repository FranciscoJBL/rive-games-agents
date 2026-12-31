---
name: rive-runtime
description: Integra y prueba proyectos de juegos Rive en el visor nativo, con RML, CLI y audio.
---

# Integración y pruebas en Rive

En el encargo de runtime, consulta [las notas de integración](references/runtime-notes.md) según la tarea. Recibe las interfaces de simulación, imagen y controles. Integra en el proyecto y deriva las correcciones de cada módulo a su responsable a través del orquestador.

Para menús, minimización, diálogos y sonido aplica [Señales y texto](../rive-games/references/senales-y-texto.md) y las [pruebas de ciclo de ventana y sonido](references/runtime-notes.md). Coordina el reloj de la interfaz, la pausa automática local, la política en red y los avisos de cambio de objetivo con reglas y HUD. Si otro agente crea los sonidos, tú verificas cuándo se reproducen en la escena integrada.

- Comprueba `rive --version`. Para un juego nuevo usa `rive create Nombre`. Lee el `AGENTS.md` del proyecto, conserva los identificadores RML y confirma propiedades con `rive schema Tipo`.
- Ejecuta `rive . --verify`, `rive inspect . --summary` y, si hay pruebas, `rive . --test`. Comprueba la entrada real y los estados finales en el visor según lo autorizado. Para sonido verifica recursos, reproducción, silencio, pausa y reanudación en el dispositivo.
- Fija con [ingeniería de motor](../rive-engine/SKILL.md) los objetivos de fluidez, recursos y latencia. Conserva evidencia de medición y comprueba el [coste de render y la respuesta en juego](references/runtime-notes.md) en la escena ordinaria y la más exigente. Comunica tiempos por cuadro, resolución efectiva y límites. Un piloto automático y un registro de memoria no acreditan rendimiento en pantalla.
- Si el orquestador te asigna el [contraste técnico](../rive-games/references/aceptacion.md), declara primero si propusiste o implementaste el cambio. En ese caso aporta los registros y deja el dictamen a otra persona. En otro caso reproduce la prueba, compara alternativas y comprueba las regresiones en la versión de entrega.
- Entrega fuentes editables y una forma breve de jugar. Indica qué se probó, si el archivo se guardó y qué quedó pendiente. Registra hallazgos reproducidos solo en tu nota. No subdelegues.

Para una sesión local sigue [memoria y cierre](../rive-engine/references/memoria-y-cierre.md). Un control de proceso se limita a los hijos propios. Separa cierre limpio, pérdida de la ventana y terminación de emergencia. Confirma si el progreso se recupera.
