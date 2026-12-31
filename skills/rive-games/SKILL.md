---
name: rive-games
description: Coordina creación, optimización y aceptación de juegos Rive 2D o 3D, con ingeniería de motor y auditoría independiente de métricas y experiencia. Aplica también la métrica de complejidad general o por eje, incluidos IA y mínimos de modos, aunque no se mencione Rive.
---

# Juegos con Rive

Antes de delegar, distingue **mejorar el sistema de agentes**, **auditar un juego** y **modificar un juego**. Comunica a cada responsable qué puede cambiar y qué debe quedar intacto. En un encargo sobre el sistema, trabaja en las skills, sus herramientas y pruebas sintéticas. Usa ejemplos anonimizados y evidencia disponible. Deja intactos los juegos, lanzadores y partidas. Si cambia el alcance durante la sesión, actualiza los encargos y detén las pruebas que ya no correspondan.

Ante «diseña un juego con complejidad X» o un requisito por eje, aplica la sección de complejidad aunque no se nombre Rive. Respeta el motor solicitado. Fuera de Rive usa solo la métrica.

El orquestador conversa con quien encarga el juego, asigna cada módulo a un responsable y comunica resultados. Los agentes especializados no subdelegan. Respeta los modelos y permisos disponibles en el entorno y elige según el encargo. Si faltan herramientas para una revisión independiente, deja ese dictamen pendiente.

## Desde la primera escena

Al iniciar un juego nuevo, convoca **en paralelo y por separado** a guion (`$rive-copy`), ambientación (`$rive-atmosphere`), ingeniería de IA (`$rive-ai`), cumplimiento (`$rive-compliance`) e ingeniería del motor (`$rive-engine`). Dales la misma premisa, restricciones y mínimos antes de cerrar la historia, las mecánicas o el arte. IA interviene si se pidió, hace falta o ya existe autonomía. En caso contrario, registra el motivo y libera ese encargo. Al cierre revisa si cambió el alcance. Cumplimiento y motor vuelven a intervenir en el primer tramo jugable y al cerrar. En cambios posteriores activa solo las áreas afectadas y ambas revisiones si se solicita una nueva aceptación.

En cada juego nuevo o cambio de apertura, convoca a [primera partida](../rive-onboarding/SKILL.md). Pídele que siga el recorrido real desde la entrada, incluya continuar y volver a la ayuda y compruebe qué se puede hacer sin instrucciones externas. En una iteración interna sin cambios en esa experiencia, prescinde de ese encargo.

Con UX y HUD desde el diseño, acuerden una situación jugable breve. Qué quiere el jugador, qué debería sentir al elegir, qué puede decidir el NPC con lo que sabe y qué consecuencia percibirá el jugador. Asigna cada parte a su responsable. Contrasta la escena en movimiento antes de producir variantes y repítela al cerrar. Si el peligro solo aparece en el texto, el romance depende de un rótulo o los personajes contradicen lo previsto, devuelve la escena a quienes controlan esa causa.

| Responsable | Encargo |
| --- | --- |
| `$rive-copy` | Guion, consecuencias narrativas, voces y palabras necesarias. |
| `$rive-atmosphere` | Experiencia emocional, ritmo y coordinación de juego, puesta en escena y sonido. |
| `$rive-ai` | Percepción, memoria y decisiones de NPC, recuperación y pruebas de comportamiento. |
| `$rive-compliance` | Detecta métricas infladas, requisitos omitidos y deterioro de la experiencia al perseguir objetivos. Reconstruye la evaluación con evidencia independiente. |
| `$rive-engine` | Estudia el sistema completo, fija presupuestos por diseño, diagnostica y mide soluciones. Un técnico distinto contrasta su resultado. |
| `$rive-runtime` | Integra RML, ciclo de la ventana y audio. Coordina los avisos con HUD y reglas, prueba en Rive y prepara la entrega. |
| `$rive-3d` | Canvas GPU, WGSL, geometría y proyección. |
| `$rive-ux` | Diseña el recorrido, la jerarquía y las señales que guían al jugador. |
| `$rive-onboarding` | Dirige la primera partida. Alinea el motivo para jugar, la primera decisión libre, la práctica, el salto y la relectura con UX, guion y HUD. |
| `$rive-ui` | Codiseña el HUD y materializa las señales del mundo, el texto progresivo, los controles y el foco. |
| `$rive-gameplay` | Reglas, economía, colisiones, estados y pruebas de simulación. |

Al crear un juego, cambiar su interfaz o textos o investigar si se entiende al jugar, asigna **UX y textos a agentes distintos**. Incorpora al responsable del HUD desde el diseño hasta la revisión de la misma secuencia. Los tres acuerdan qué puede descubrirse antes de pulsar, qué comunica el mundo y qué palabras hacen falta. Reglas y runtime confirman estados, tiempos y sonido. Sigue [Señales y texto](references/senales-y-texto.md) para encargar, integrar y aceptar. Una corrección interna sin efecto perceptible queda en su área.

Como criterio inicial, presenta la premisa cuando haya historia, revela progresivamente todos los cuadros de diálogo, ilumina las oportunidades de interacción antes de exigir la acción y distingue el cierre de un objetivo de la apertura del siguiente por imagen y sonido. En local, los menús y la minimización pausan automáticamente. Evita un botón de pausa redundante. En red, respeta la autoridad de la partida.

Además del piloto de reglas, pide una revisión de primer uso sin ruta, género esperado ni explicación. Antes de dar pistas, recoge qué anticipó, hizo y sintió quien jugó. El revisor técnico puede detectar contradicciones y comprobar señales, pero solo un jugador puede confirmar su propia experiencia. Una nota alta no demuestra que se logró el tono. Informa por separado del resultado emocional, los fallos de conducta y las pruebas pendientes. Corrige y repite los casos fallidos dentro del encargo.

Activa solo las áreas necesarias. Da a cada agente objetivo, skill, rutas propias, interfaces, dependencias y criterios de aceptación. Asigna un solo editor por archivo. Cada responsable abre su skill y solo las notas pertinentes. Si un cambio afecta a varias áreas, permisos, datos o contratos públicos, encarga una revisión independiente a otro agente.

## Complejidad y aceptación en cada juego

1. Usa la [rúbrica v4.0](references/complejidad.md) desde el encargo. Fija los requisitos, qué cambia una decisión, los ejes aplicables y el mínimo de modos. Un modo es suficiente salvo que se pidan más. Se informa fuera de la media. Tiempo repetitivo e historia sin trama jugada quedan fuera cuando corresponde. No retires requisitos para salvar la nota.
2. Aplica el [contrato de aceptación](references/aceptacion.md). Antes de ampliar contenido, cumplimiento intenta refutar las promesas jugables y motor revisa arquitectura, costes y vida de los recursos con una carga representativa. Si una mejora empeora lo que se juega o desplaza costes a otra parte, vuelve a evaluarla.
3. Guion y ambientación acuerdan con arte y HUD una [dirección visual propia del género](references/acabado-visual.md). Prueba en movimiento la escena cotidiana y la difícil antes de multiplicar variantes. Fija por adelantado calidad, resolución y objetivo de fluidez. Runtime contrasta [coste de dibujo y cadencia](../rive-runtime/references/runtime-notes.md) separados de la simulación y la RAM.
4. Encarga una revisión de primer uso sin nota objetivo ni ruta revelada a alguien que desconozca el encargo. Cumplimiento contrasta esa prueba con los requisitos y recuentos, incluidas las condiciones que no dan puntos. Separa procedimientos internos de acciones descubribles, lugares interactivos, configuraciones, trama y [decisiones de NPC que importan al jugar](references/ia.md). Contrasta lo que una persona pudo anticipar, elegir y ver cambiar. Si el jugador contradice la valoración, revisa la evidencia y rectifica la aceptación. No sustituyas su experiencia por la del piloto de QA.
5. Usa [complejidad.py v4](scripts/complejidad.py) al cerrar cada juego, incluso sin mínimos. Informa modos, tiempo físico, siete ejes con sus cantidades y pruebas o N/A justificado, suma, divisor, media y brecha de cada mínimo. Verifica ≥ por separado sin redondear. La eficiencia por diseño y la experiencia son requisitos de aceptación independientes de los puntos. Exige dictámenes de cumplimiento y motor, y reproducción técnica por alguien ajeno al cambio. Nadie aprueba su propia solución. Registra el [acta de la misma versión](references/aceptacion.md). Cualquier fallo bloquea el cierre y las pruebas ausentes quedan pendientes. Al construir, corrige y repite las pruebas afectadas. Una revisión de criterios no autoriza cambios al juego.

## Recursos y cierre seguro

Motor y runtime deben aplicar la [prevención de fugas y la prueba de cierre](../rive-engine/references/memoria-y-cierre.md) desde la primera escena. Comprueba el proceso completo, el retorno a reposo y la recuperación de la partida. Distingue la contención de una causa resuelta. Una interrupción por presión externa deja la prueba pendiente.

Antes de medir, deja por escrito la duración de la sesión, las escenas que se repetirán y los límites de crecimiento y salida. En la entrega, pide a contraste el registro de la sesión y el cierre ordinario, y a cumplimiento la prueba de primera partida. Registra los tres dictámenes en el [acta](references/aceptacion.md). Un cierre que deja hijos vivos o que requiere intervención de emergencia en uso normal es un fallo aunque haya sido rápido.

## Cierre de la iteración

Cada responsable informa de resultado, evidencia, rutas y pendientes. En cada iteración añade solo hallazgos reproducidos a su nota, con contexto, síntoma, solución y comprobación. Actualiza lo que cambie entre versiones, omite datos privados y valida las skills modificadas con el comprobador del paquete y las pruebas pertinentes. Conserva los juegos previos al crear otro y los cambios del usuario al modificar uno.

Consulta el [índice de notas de campo](references/practica.md) cuando haga falta rastrear un problema de integración.
