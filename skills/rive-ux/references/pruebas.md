# Cómo probar una decisión

## Disponibilidad, descubrimiento y efecto

En Vuelo el piloto completó 24 rutas con el avión de serie, 86 activaciones de Espacio y ninguna de radio, escudo o tonel. Se podían omitir. El jugador solo reconoció pilotar y entregar. El hangar estaba en portada, pero esa posición no acreditó que se descubriera la personalización. Revisa la primera entrada, la reanudación y el paso entre misiones, sin asumir que se abre cada menú. No conviertas lo opcional en un trámite obligatorio.

Antes de revelar el control, observa qué intenta hacer la persona y por qué. Después comprueba si puede identificar el cambio, usarlo otra vez o decidir omitirlo a sabiendas. Para personalización sigue el cambio hasta el juego. Para historia, pregunta qué ocurrió y qué cambió a raíz de ello sin sugerir respuestas. Para IA y mundo, contrasta la misma oportunidad con y sin intervención. Registra la ayuda necesaria. Si falla, revisa la oportunidad, la puesta en escena y la consecuencia antes de añadir instrucciones. Informa por separado inventario, uso espontáneo y uso tras recibir pistas.

## Formula una predicción que pueda fallar

En lugar de «se entiende el panel», prueba si alguien puede señalar qué unidad cambiará, prever qué perderá al confirmar y cancelar sin perder nada. En una maniobra, localiza el último instante en que aún se puede corregir. Ajusta la prueba a la duda.

| Evidencia disponible | Qué se puede afirmar | Qué queda abierto |
| --- | --- | --- |
| Reglas, boceto o captura | Hay contradicción entre valores, falta una señal en ese estado o se solapan dos elementos. | Orden, duración, respuesta de la entrada y comprensión. |
| Secuencia en el visor o grabación | Qué se vio y cuándo, qué se ocultó y cómo respondió ese recorrido. | Qué habría entendido alguien nuevo. |
| Entradas programadas e inspección experta | El recorrido ensayado alcanza el estado previsto o reproduce el fallo. | Descubrimiento espontáneo, esfuerzo, preferencia y uso físico del dispositivo. |
| Primera partida observada | Qué hizo esa persona, en esas condiciones, con qué ayuda y qué declaró después. | Generalización a otras personas, plataformas o necesidades. |

## Primera partida sin la solución

Pide a alguien que no conozca la ruta que juegue desde el inicio sin guía, guion de teclas ni nombres de objetivos revelados por el equipo. Usa solo participantes y medios ya autorizados. Si no hay participantes, el orquestador encarga a un revisor sin contexto una predicción a partir de la escena **anterior** a la acción, sin código, solución, mapa de pruebas ni comentarios del equipo. Revela luego el resultado para contrastarlo. Identifica esta alternativa como inspección experta. La comprensión humana queda pendiente.

| Ensayo según las mecánicas presentes | Qué observar y qué haría revisar el diseño |
| --- | --- |
| Inicio, omisión y regreso | Tras el primer gesto, qué cree que está pasando y qué intenta. Si solo recuerda una orden, revisa el motivo y su recuperación. |
| Acción sin pista de misión | Fuera de alcance, con otro destino activo, incluye un objeto válido, uno parecido y un rival o distracción. Observa qué atrae el primer intento. Prueba luego otro ejemplar sin la ayuda inicial, uno agotado y dos válidos contiguos. Si hace falta nombrar la fuente, revisa la señal previa. |
| Error o intento a distancia | Comprueba que se pueda localizar el blanco sin errar primero. Con el blanco cambiado o ausente, cualquier texto debe seguir siendo verdadero y útil. |
| Cierre y apertura | Superpón recompensa y peligro. Interrumpe, omite la animación o vuelve más tarde en silencio. Comprueba si distingue lo cumplido, lo disponible y lo obligatorio. Cambia el destino sin cambiar de tarea y cambia de tarea sin mover el destino. |
| Diálogo y menú | Prueba apertura, pulsación sostenida, doble gesto, salto, lectura lenta, volver a abrir, submenú y minimización. Verifica que ninguna réplica, recompensa o elección se ejecute por arrastre. |

Observa antes de preguntar. Si hay bloqueo, ofrece primero solo la meta y después la mínima pista necesaria. Anota en qué momento hizo falta ayuda, dónde miró o actuó según evidencia, qué esperaba, qué ocurrió y si transfirió lo aprendido. Que el piloto conozca la posición exacta o que el jugador progrese comprando deja sin evaluar el descubrimiento de la extracción. La experiencia relatada en Faro corrige esa laguna del piloto anterior.

## Mira el momento anterior y el siguiente

Reproduce la misma situación desde antes de la pista hasta la siguiente decisión a velocidad real. Repite con la distracción más plausible, por ejemplo un cobro mientras se reasigna una ruta, o dos amenazas seguidas. Usa el avance cuadro a cuadro para localizar el problema tras verlo en contexto.

**Tiempo útil.** Anota cuándo la señal se distingue del fondo, cuándo deja de ser visible y hasta cuándo una entrada cambia el resultado. Si la ventana útil es mínima, ensaya anticipar la pista, reducir interferencias o permitir una consulta segura. Registra aparte la entrada y su primera respuesta visible. Una captura del visor sin la pulsación física no mide la latencia completa del dispositivo.

**Muestreo de señales breves.** En Estación la consola se habilitó en el paso 519 y el piloto pulsó E en el 520. La grabación a 12 fps saltó del 517 al 522 y parecía que acercarse bastaba para activarla. Cruza la traza de estados con las imágenes. En una repetición aparte, esperar 30 pasos antes de pulsar dejó ver el cambio de «WASD» a «E Dar corriente» y luego la confirmación. Conserva la ruta original para medir tiempos.

**Reloj de Rive CLI.** Con `--commands`, los gestos también pueden adelantar la simulación. En Puerto con Rive CLI 1.16.0, desde el paso 40, las capturas tras `pointer move`, `key key1` y `pointer click` consecutivos coincidieron por SHA-256 con los pasos 41, 43 y 46 de una ejecución sin entradas. Para llegar al instante previsto a 60 pasos/s, descuenta de `advance` los pasos que ya consumió cada gesto en ese tramo (1, 2 y 3 respectivamente). En la traza de Estación, `pointer down` y `pointer up` consumieron un paso cada uno y `screenshot` ninguno. Recalibra si cambian la versión o los gestos. Usa una escena animada donde esas entradas de prueba no alteren el aspecto por sí mismas.

**Control.** Repite con el blanco más veloz y con el más lento. [Un estudio de selección de blancos móviles con ratón](https://doi.org/10.1109/ISM.2016.0125) encontró una interacción entre velocidad y retardo. Comprueba si se percibe el aviso a tiempo y, por separado, si la respuesta al mando permite completar la maniobra. El estudio no fija un límite para otros dispositivos.

**Ritmo.** Contrasta velocidad normal y acelerada si existe. Diferencia reloj del mundo, duración real del mensaje y pausa. [XAG 116](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-116-time-limits) recomienda para textos temporizados de tutorial o diálogo permitir ajustar su duración hasta al menos diez veces la inicial o avanzar manualmente sin límite. Excluye plazos esenciales de la propia mecánica. Evita fijar una duración universal a partir de la longitud del texto.

**Variantes.** Si dudas entre dos señales, mantén cámara, estado inicial, eventos y dispositivo comparables. Cambia el factor en discusión. Si la experiencia inicial importa, quien ya aprendió una variante puede evaluar la repetición, pero su segundo intento ya tiene esa ventaja.

## Cuando haya jugadores nuevos

Observa el primer intento sin nombrar el control ni revelar la solución. Registra la primera acción intencional, la oportunidad perdida, las correcciones y la ayuda que hizo falta. Si importa el tiempo, deja las preguntas para después de la maniobra. Pregunta qué esperaban y qué cambió. Busca otra situación que requiera aplicar el mismo principio sin ayuda.

En Órbita, la nave empieza alineada con el primer aro. Para evaluar si se entendió la mira, observa cuándo empieza la corrección hacia el segundo aro y cómo se ajusta la trayectoria antes de cruzarlo.

Separa un error de interpretación de una ejecución difícil o una elección deliberada. Si la persona percibió la advertencia y decidió arriesgarse, perder puede ser compatible con una interfaz clara. Anota también las barreras que impedirían verificar una conclusión, como la falta de mando físico o de participantes que usen una tecnología de asistencia.

**Fundamento metodológico.** [Pinelle, Wong y Stach](https://course.ccs.neu.edu/is4300f16/ssl/pinelle-chi08.pdf) derivaron heurísticas de reseñas de 108 juegos de PC. Señalan que el propio reto puede incluir errores. La [guía de investigación con jugadores de UC Santa Cruz](https://gur.ucsc.edu/testing-methods) distingue evaluación heurística de observación con participantes. Usa la inspección para localizar riesgos y reserva las afirmaciones de comprensión para la evidencia correspondiente.
