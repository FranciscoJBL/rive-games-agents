# IA de personajes · v4.0

La IA mide el repertorio y la capacidad de adaptación que un personaje demuestra al jugar. Un rival, un compañero, un animal o una trabajadora pueden requerir decisiones autónomas. La tecnología elegida, los atributos de combate y el número de copias carecen de valor por sí solos.

## Cuándo entra en la media

Decídelo con guion y ambientación antes de diseñar los encuentros. Revisa la decisión al cerrar si cambió el alcance.

- **Aplica** si el usuario pide IA, si la experiencia requiere decisiones propias de los NPC o si hay autonomía en el juego. Entra en la media aunque el resultado sea bajo. Si se constata que no existe la conducta requerida, usa cero e indica la carencia. Si falta probarla, deja pendientes la nota, la suma y la media. Nunca reduzcas el divisor para salvar un mínimo.
- **No aplica** cuando no se pide ni se necesita IA y tampoco existe autonomía en la entrega. Justifica su exclusión del divisor. Un paisaje sin personajes o una obra con actores que siguen un libreto fijo pueden entrar aquí. La presencia de una animación o un personaje por sí sola no decide el caso.

Si la jugabilidad pide escoltar a alguien capaz de elegir refugio, una secuencia fija no exime de evaluar la IA. Si solo se pidió una escena coreografiada, no inventes esas decisiones para sumar puntos. El uso de herramientas de IA durante la producción queda fuera de esta medida. Un personaje que recita diálogos generados sin tomar decisiones tampoco suma por la cantidad de respuestas.

## Qué cuenta

**T** es el número de familias de decisión verificadas. Una familia resuelve una pregunta jugable autónoma con alternativas y consecuencias distinguibles. Por ejemplo, decidir si investigar un ruido o mantener la ronda. Cuenta una vez la elección completa, incluidas las alternativas de abstenerse o abandonar. Para separar dos familias, demuestra que responden a preguntas diferentes y que una puede cambiar de forma independiente de la otra en la partida.

**D** es el subconjunto de T que demuestra adaptación a un segundo factor independiente. Mantén la primera señal, cambia solo el nuevo factor y observa un cambio útil de intención, estrategia o prioridad. La información puede proceder de la situación presente o de un recuerdo válido. Cuenta la familia una sola vez en D aunque considere más factores. Un ajuste de velocidad, otro umbral de la misma distancia o un camino automático diferente hacia el mismo blanco no bastan.

### De la prueba técnica a la partida

Registra por separado familias implementadas y familias acreditadas. Solo las segundas entran en T y D. Quien juega debe poder distinguir una conducta con propósito y atribuirle un cambio que afecte a su decisión. No hace falta ver el algoritmo ni adivinar estados secretos. Prueba una bifurcación en la que las estrategias de ambos cambien y observa cómo reacciona la persona, con la ayuda recibida. Contrasta también dejar actuar al NPC. Si ya cedía el paso al ocupar el centro, pedir paso desde el mismo sitio no demuestra que la radio importe. Prueba desde otra posición antes de que el rival se comprometa.

En Vuelo el ensayo interno distinguió 19 familias y 15 adaptativas. El jugador no reconoció autonomía. Para esa experiencia T y D son cero y el eje permanece en la media porque se ofreció tráfico inteligente. Conserva los ensayos internos como diagnóstico. Si nadie lo ha probado, deja pendiente la medida en vez de inventar un cero.

### Prueba por familia

1. Fija situación, propósito, percepción permitida, entradas y resultado esperado. Usa la misma semilla si hay azar. Contrasta A y B cambiando una señal. Comprueba qué decide el NPC y cómo afecta a la partida. Una elección determinista puede contar. Una animación de proximidad sin decisión ni alternativa jugable no cuenta.
2. Para D repite con la primera señal presente, cambiando solo el segundo factor. Descarta diferencias accidentales causadas por otra semilla, un error de colisión o información que el personaje no posee. Con azar, verifica el patrón en repeticiones emparejadas.
3. Comprueba continuidad y recuperación ante una interrupción pertinente, como perder el blanco o encontrar el destino ocupado. Observa en juego que se entiende la respuesta allí donde sea importante, que hay oportunidad de actuar y que el personaje no queda atrapado ni duplica efectos. Guarda evidencia breve por familia, por ejemplo escena, A/B, contraste adicional, recuperación y ruta de la prueba.
4. El revisor contrasta el recuento con la versión integrada, agrupa equivalentes entre personajes y repite los casos dudosos. Una familia que falla se corrige y se vuelve a probar antes de acreditarla. Un bloqueo, una ventaja por información prohibida o una conducta esencial ausente sigue siendo un fallo de aceptación incluso si otras familias bastan para la puntuación.

No sumes copias, niveles, líneas de diálogo, combinaciones de estados ni pasos internos de una misma maniobra. Si varios NPC resuelven la misma pregunta del mismo modo, cuentan una vez. Una decisión coordinada de grupo puede ser distinta de la individual si cambia lo que hace el grupo y se prueba por separado.

## Conversión logarítmica

Se usan enteros `0 ≤ D ≤ T`. La cantidad efectiva es **q = min(T, 1 + 2D)**. Aplica la [curva común](complejidad.md) con **R = 5 y B = 5**. Es una convención de diseño. La primera decisión simple aporta una unidad. Para acreditar cada pareja adicional hace falta una familia adaptativa dentro del total. Así, dividir una conducta en muchas reacciones elementales no permite seguir subiendo. No hay techo fijo si crecen tanto el repertorio como la adaptación.

Para un objetivo de IA, invierte la curva y redondea hacia arriba al entero N. Exige simultáneamente **T ≥ N** y **D ≥ piso(N/2)**. Pide `--objetivo ia 8` para ver el cálculo de ese caso.

Los ejemplos se redondean a cuatro decimales para su lectura. Verifica cada requisito con el valor sin redondear. Diez unidades superan 8 puntos, pero quedan ligeramente por debajo de 8,0103.

| Caso ilustrativo | T | D | q | Puntos de IA |
| --- | ---: | ---: | ---: | ---: |
| Una ronda fija en vez de la autonomía solicitada | 0 | 0 | 0 | 0 |
| Una elección simple, aunque la compartan cien guardias | 1 | 0 | 1 | 1,3152 |
| Cinco decisiones, una adaptativa | 5 | 1 | 3 | 3,3904 |
| Cinco decisiones, dos adaptativas | 5 | 2 | 5 | 5 |
| Diez decisiones, cinco adaptativas | 10 | 5 | 10 | 8,0103 |

**Ejemplo de conteo.** Hay trabajo si llega un pedido y la repartidora puede reservarlo. Sin pedidos vuelve al puesto. Con los mismos pedidos, recordar que una tienda está cerrada la hace priorizar otra. Si la segunda cancela, libera la reserva y reevalúa. Si se prueban esas variantes para la pregunta «¿qué pedido atender ahora?», anota T = 1 y D = 1. Una segunda repartidora con la misma política deja los recuentos intactos. Decidir si auxiliar a una compañera en peligro podría aportar otra familia si tiene su propia alternativa y prueba.
