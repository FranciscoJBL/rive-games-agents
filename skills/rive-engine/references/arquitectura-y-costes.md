# Arquitectura y costes antes de producir

## Fijar el objetivo y el margen

Conserva los objetivos del usuario y del proyecto. Si faltan cifras, propón valores verificables para el dispositivo y el uso previstos, documenta el fundamento y explicita los supuestos. Fíjalos antes de comparar variantes. Una máquina distinta puede ayudar a diagnosticar. Declara pendiente lo que no se haya comprobado en el destino exigido.

| Decisión inicial | Qué concretar para poder comprobarla |
| --- | --- |
| Destino | Equipo, sistema, versión de Rive, backend si se conoce, lanzador, modo de ventana, escala, frecuencia de pantalla y sincronización. Distingue píxeles de salida, resolución interna y tamaño de cada destino de dibujo. |
| Experiencia | Calidad visual y sonora, legibilidad en movimiento, controles, precisión, población y comportamiento de NPC. Define ejemplos observables de lo que debe mantenerse. |
| Carga | Describe la partida habitual y el máximo alcanzable según las reglas. Incluye las coincidencias costosas, como cambio de zona con enemigos activos, avisos y efectos. Anota la ruta, semilla, cámara y estados que demuestran haber alcanzado cada carga. |
| Tiempo | Para la cadencia objetivo, el intervalo de referencia en ms es `1000 / imágenes por segundo`. Fija límites y tolerancias para percentiles, frecuencia y rachas de cuadros tardíos, respuesta a la entrada, arranque hasta control efectivo y transiciones. |
| Recursos | Fija margen para picos de memoria y coexistencia de escenas, crecimiento permitido en régimen estable, límites de colas y tiempos de recuperación y cierre. Justifica la duración de la prueba por la sesión prevista y los ciclos que podrían acumular trabajo. |

Identifica el camino que determina cuándo puede presentarse una imagen. Distingue trabajo en serie, solapado, esperas y colas entre CPU, GPU y presentación. Reserva margen para el anfitrión y para ráfagas. Da a cada responsable un coste previsto en unidades medibles, su límite y la observación que obligaría a revisar el diseño. Comprueba después el intervalo completo. Sumar percentiles parciales o tiempos solapados induce a error.

## Seguir una acción de extremo a extremo

Traza para cada ruta crítica quién produce y consume el dato, a qué frecuencia, qué lo invalida y qué ocurre si llega tarde, dos veces o tras cambiar de escena. Contrasta los límites del diseño con el código que se ejecuta realmente.

- **Relojes y autoridad.** Separa tiempo real, simulación, animación de interfaz y audio. Localiza pasos de recuperación, recortes del delta y orden entre lectura de entrada, avance, colisión, eventos y dibujo. Acota la recuperación tras un bloqueo y mide el tiempo perdido. Preserva la autoridad de red si existe. El dibujo repetido de un mismo estado debe conservar los efectos de juego.
- **CPU y datos.** Estima trabajo por segundo y por pico multiplicando frecuencia, objetos activos y operaciones por objeto. Revisa pares de colisión, búsquedas, navegación, cambios de texto, recorridos de tablas, asignaciones por cuadro y recolección. Comprueba si recalcular al cambiar un dato o repartir trabajo conserva precisión y tiempos de reacción. Define cuándo invalidar cada caché.
- **Dibujo.** Cuenta actualizaciones de formas, trazados, recortes, capas superpuestas, composición y transferencias. En 3D registra llamadas, geometría visible, pases, píxeles, muestras y frecuencia real por destino. Un pase fijo puede costar lo mismo al reducir la ventana. Revisa con [3D](../../rive-3d/references/3d-notes.md) la vida de texturas, vistas de profundidad y búferes al redimensionar.
- **Eventos y espera.** Para entrada, audio, avisos y mensajes del anfitrión define capacidad, orden, prioridad, plazo, cancelación y conducta al saturarse. Agrega únicamente eventos equivalentes que puedan sustituirse. Conserva transiciones de tecla, cambios de objetivo y operaciones persistentes. Protege al consumidor de duplicados y mensajes de escenas antiguas. Prevé qué hacer si deja de leer o responder.
- **Memoria y ciclo de vida.** Para cada recurso relevante nombra propietario, momento de creación, límites de reutilización, evento de liberación y comportamiento al fallar. Estima el pico de escenas solapadas, texturas y copias temporales. Incluye escuchas, temporizadores, voces de audio, procesos e identificadores del sistema. Comprueba cancelaciones, cargas parciales y cierre mientras hay trabajo en curso.

## Decidir antes de extender la escena

Ensaya el tramo representativo con controles, interfaz, sonido y carga de juego reales. Si aún falta contenido, distingue lo medido de lo proyectado y explica qué coste podría crecer con la escala. Detecta pronto recursos sin límite, dependencias circulares y trabajo redundante aunque el prototipo todavía parezca fluido. Si los datos agotan el margen, revisa la arquitectura con el área propietaria y repite el tramo antes de multiplicar variantes. Vuelve a medir con el contenido final.
