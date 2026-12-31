# Complejidad jugable · v4.0

La pregunta central es qué decisiones puede descubrir, tomar y reconocer quien juega. Mantén dos registros separados. El inventario técnico dice qué está implementado. La evaluación identifica qué llegó a la partida. Una rama de código, el nombre de una misión o un ensayo que ya conoce la solución solo prueban el primero.

## Perfil y evidencia

1. Antes de construir, fija la experiencia, los modos previstos, los requisitos por eje, los objetivos físicos, los ejes aplicables y el motivo de cada exclusión. Anticipa un ejemplo jugable de cada capacidad importante. Motor y runtime fijan objetivos de fluidez y recursos adecuados al género, equipo, calidad y resolución. Cumplimiento identifica cómo se podría inflar la medida o sacrificar la experiencia para obtenerla. Sigue el [contrato de aceptación](aceptacion.md). Anota la versión evaluada.
2. Por familia guarda una fila breve. **Oportunidad** en un punto al que se llega jugando normalmente. **Decisión** que la persona puede tomar, incluido qué pasa si se abstiene. **Cambio** reconocible en lo que ocurre o conviene hacer después. **Prueba** con versión, escena, entrada, ayuda recibida y resultado. Agrupa equivalentes, contrasta alternativas y declara el alcance de la muestra. Revisa inicio, reanudación y situaciones representativas posteriores. No obligues a usar todas las opciones ni reveles secretos.
3. Haz un primer recorrido sin guía ni lista de teclas de QA. Antes de dar pistas, registra qué se intentó y qué cambió. Una revisión independiente de la experiencia integrada puede contrastar las posibilidades jugables, pero distingue siempre al revisor de una persona que jugó. Un piloto automático, un catálogo y capturas escogidas no bastan para afirmar descubrimiento, fluidez o emoción. Consulta [señales y texto](senales-y-texto.md) y [pruebas de primer uso](../../rive-ux/references/pruebas.md).
4. Una elección advertida pero deliberadamente descartada puede contar si se prueba su efecto. Si el jugador informa que nunca vio la posibilidad, registra la discrepancia, retira el crédito afectado de **su evaluación** y verifica de nuevo desde el punto anterior a la decisión. No atribuyas al jugador funciones que solo encontró el equipo. Distingue esa experiencia de la disponibilidad técnica. Una ausencia constatada aporta **0** en un eje aplicable. Lo desconocido queda **pendiente**. Si estimas un escenario, nómbralo provisional y declara cada supuesto. **N/A** se reserva para un eje ajeno a la experiencia. No asignes cero a datos desconocidos ni retires un eje exigido o fallido para subir la media.
5. Revisa el perfil al cerrar y después del feedback. Justifica y versiona cualquier cambio de alcance. Conserva las cifras anteriores como históricas, incluida cualquier aceptación retirada. Compara juegos con la misma versión y ejes comunes. Muestra el divisor.

## Modos y duración

**Modos M ≥ 1.** Informa el recuento entero y la descripción de cada modo, siempre fuera de la suma y el divisor. Un modo es un conjunto de objetivos, reglas y decisiones que exige aprender una forma distinta de jugar. Prueba si la misma estrategia resuelve ambas actividades con un cambio de nombres, dificultad, mapa, velocidad o decorado. En ese caso es el mismo modo. Menús, personalizar el avatar y leer entre misiones tampoco crean modos. Volar siguiendo aros y soltar la carga es uno. Gestionar en otra fase una red de rutas con costes, asignación y riesgo puede ser otro si se juega y tiene consecuencias propias. Un modo puede bastar perfectamente. Si se piden M modos, comprueba ese mínimo por separado. Cero modos indica ausencia de juego.

**Duración.** Informa siempre el tiempo activo hasta la primera meta, el método y sus límites. En un juego abierto fija un ciclo representativo antes de probar. Mide a ritmo normal, sin derrotas, pausas, lectura bloqueante, reintentos, esperas ni carga. Separa tiempo simulado de tiempo real de la sesión y de la prueba técnica.

- Si toda la propuesta consiste en repetir la misma política de acción, deja la duración **N/A**, aunque haya muchos niveles o modos equivalentes. En ese caso informa los modos en lugar de puntuar el reloj.
- Si la progresión cambia lo que se aprende o decide, suma solo tramos acreditados. Marca inicio, fin, cambio exigido y prueba. Fusiona el tutorial y las variantes de una misma situación. Descuenta el relleno recurrente y evita contar intervalos solapados. Un único modo con problemas genuinamente distintos puede puntuar. No basta cambiar la longitud, aumentar la vida del rival o pedir más precisión.
- Un mínimo de segundos u horas se comprueba contra tiempo activo medido. Un mínimo de puntos de duración requiere progresión acreditada. Un bucle repetitivo no puede satisfacer este último, aunque cumpla el requisito físico. Si se piden ambos verifica los dos.

## Reglas de recuento

- **Acciones.** Agrupa por intención y decisión, no por tecla, eje, nombre del objeto, animación o función de código. Girar, subir, bajar, acelerar y frenar para seguir una trayectoria son pilotar. Separa otra operación si cabe decidir cuándo, cómo o si conviene hacerla, con propósito y efecto reconocibles distintos. Dar la orden manual de entrega puede ser la segunda. Pulsar siempre el mismo botón en el blanco prescrito sigue siendo una operación aunque cambie de herramienta. Dos usos de una tecla sí pueden separarse si resuelven problemas diferentes y exigen elecciones distintas. Menús y acciones automáticas quedan fuera.
- **Gráficos.** Consulta [arte y acabado](acabado-visual.md) antes del primer boceto. La nota depende del menor avance acreditado entre variedad, detalle propio y calidad comparada durante la acción. Una dirección artística intercambiable, un fallo de lectura o movimiento deficiente no se compensan añadiendo geometría.
- **Mundo.** q = Z + N/4. Z cuenta espacios de decisión funcionalmente distintos. Un recorrido lineal homogéneo aporta una unidad en total, aunque atraviese cientos de hitos y biomas. Otra zona necesita oportunidades propias de investigar, intervenir, navegar por alternativas o modificar el lugar que cambien la estrategia. N son sitios adicionales con interacción o estado independiente, por ejemplo muelles que cabe operar y desarrollar por separado. No vuelvas a contar la misma oportunidad en Z y N. Excluye distancia, áreas de paso, obstáculos o aros sucesivos, decorado, puntos de control, copias y menús de selección. Sin espacio jugable, Z = N = 0. Describe aparte extensión, ambientaciones y número de rutas.
- **Personalización.** Cuenta familias independientes de elección visible y persistente durante la partida. Prueba dónde se descubre, una alternativa al valor inicial, su efecto al volver al juego y la posibilidad de conservarla. Una paleta con cien colores aporta una familia. Agrupa preajustes, ranuras y piezas que solo reproducen la misma decisión. No sumes combinaciones, defaults, ajustes de interfaz o desbloqueos automáticos. Si no se descubre ninguna, registra cero para esa experiencia y el inventario aparte.
- **Historia.** N/A si el juego prescinde de un hilo narrativo jugado y nadie lo ha exigido, incluso si hay ficción de fondo. Un solo modo admite trama. Si era parte exigida de la experiencia y no llega al jugador, conserva el eje y registra el fallo. Comprueba qué pasó, por qué importaba y qué cambió después sin sugerir la respuesta. Una cadena causal puede ser lineal o sin palabras. Cuenta cada cambio de situación o personaje reconocido una vez, con media unidad por cambio exclusivo de otras ramas realmente contrastadas. Excluye texto disponible, cartas por sí mismas, capítulos, instrucciones, elecciones cosméticas y relecturas. No multipliques por finales combinatorios.
- **IA.** Consulta la [prueba técnica y perceptiva](ia.md). La autonomía requerida u ofrecida entra en el divisor. Solo puntúa una decisión si se ven las alternativas y el efecto sobre cómo se juega, además del contraste técnico A/B y recuperación. La IA que existe solo en registros aporta cero a la experiencia en la que pasó inadvertida. N/A si ni se pide ni se necesita ni existe autonomía.

## Cálculo sin techo

Usa la misma unidad para planificar y auditar. Incluye siempre acciones, gráficos, mundo y personalización. Añade duración, historia e IA cuando correspondan. Suma solo las notas aplicables y divide por su cantidad. Conserva los ceros. Los modos, el tono y el rendimiento quedan fuera. No reemplaces ejes excluidos por un bono.

| Eje | Medida q | Referencia R | Puntos B |
| --- | --- | ---: | ---: |
| Acciones | Intenciones jugables | 5 | 5 |
| Duración | Segundos con progresión | 249 | 2 |
| Gráficos | Relación conjunta frente al referente | 1 | 5 |
| Mundo | Z + N/4 | 2 | 2 |
| Personalización | Familias elegibles | 1 | 1 |
| Historia | Cambios principales + exclusivos/2 | 1 | 1 |
| IA | min(T, 1 + 2D) | 5 | 5 |

Con r = q/R, si r ≤ 1 calcula B × log₂(1 + r). Por encima, B + 10 × log₁₀(r). La inversa para pedir s puntos es R × (2^(s/B) − 1) hasta B y R × 10^((s−B)/10) por encima. Desde la referencia duplicar q añade unos 3,0103 puntos y multiplicar por diez añade diez. Redondea hacia arriba solo las cantidades discretas al planificar. Ningún eje tiene máximo fijo.

Para «general x, mundo x+y» evalúa los dos mínimos independientemente con el x solicitado. Si se repiten, usa el más alto. «El doble» multiplica la cantidad, «dos puntos más» suma en la escala. Si se parte de otra versión reevalúa primero el referente bajo v4. Conserva cualquier restricción física. Verifica ≥ sin redondear. Si el usuario pide estrictamente más exige > por separado. Un exceso no compensa otro incumplimiento.

## Herramienta y cierre

Ejecuta el [calculador](../scripts/complejidad.py) con Python 3.10 o posterior desde la carpeta `skills/rive-games`. Ejemplo de la revisión de Vuelo, con una banda gráfica estimada y un fallo de rendimiento.

~~~text
python scripts/complejidad.py v4 --modos 1 --acciones 2 --tiempo 83110/60 --duracion repetitiva --inventario 62 --detalle 11 3 7 --arte 1 1 1 1 --mundo 1 0 --personalizacion 0 --historia na --ia 0 0 --rendimiento fallo --min-general 13
~~~

Resultado provisional 8,597059 / 5 ≈ 1,719412. El 5 gráfico es una estimación conservadora por paridad con Órbita, no una nota del jugador. La entrega no acredita 13. Los 24 recorridos automáticos se terminaron sin entrar al hangar ni usar radio, tonel o escudo. Esto acredita que podían omitirse. El informe de primera mano identifica qué se percibió.

- Usa `v4 --help`. Declara `--duracion SEGUNDOS` si progresa y `--tiempo TOTAL` para acreditar una magnitud física diferente. Usa `--historia Q` o `--historia na` y `--ia T D` o `--sin-ia`. El cálculo no puede observar el juego ni resolver por sí solo la aplicabilidad.
- Admite `--min-general`, `--min-acciones`, `--min-duracion`, `--min-graficos`, `--min-mundo`, `--min-personalizacion`, `--min-historia`, `--min-ia`, `--min-modos` y `--min-segundos`. Para invertir un eje usa, por ejemplo, `--objetivo graficos 9`. Los datos v2/v3 con la sintaxis antigua solo sirven para reproducir cálculos históricos.
- El estado por defecto es provisional. Usa `--evidencia contrastada` solo con las pruebas pertinentes y revisión independiente de los ejes acreditados. Usa `--rendimiento cumple` solo si el ensayo soporta el objetivo de fluidez. Si fue deficiente, usa `fallo`. Si falta comprobarlo, `pendiente`. Las dos declaraciones por sí solas no acreditan el cierre. Sigue el [acta de la versión](aceptacion.md) con `--version-juego` y `--revision` para verificar requisitos, experiencia, diseño eficiente y contraste técnico. Salidas 0 coherencia verificada, 1 fallo, 2 entrada inválida y 3 provisional o pendiente. La revisión cualitativa sigue siendo independiente. Con datos desconocidos evita inventar cantidades y valida únicamente los límites decidibles.
- Al entregar informa versión, modos, tiempo físico, perfil, medidas y notas justificadas, N/A, suma, divisor, media, requisitos y brechas. Añade la prueba de rendimiento, límites y resultado de primer uso por separado. Los problemas de jugabilidad esenciales bloquean la aceptación aunque la media alcance la meta. En una creación corrige y repite los casos afectados. En una revisión del criterio conserva el juego y documenta la evaluación corregida.
