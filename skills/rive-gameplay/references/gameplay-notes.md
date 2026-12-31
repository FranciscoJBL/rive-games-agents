# Notas de campo · gameplay

## Qué reciben HUD, texto y audio

- Expón de forma coherente el rumbo sugerido, el candidato perceptible y el blanco sobre el que se puede actuar. Pueden ser tres objetos distintos o faltar. Comparte identificador, posición de referencia, verbo, estado y causa comprobada del bloqueo. Distingue distancia, obstáculo, material, agotamiento y ausencia de blanco. No conviertas la ausencia en un diagnóstico de distancia. Usa criterio estable entre candidatos y revalida el blanco al ejecutar. Si cambió, evita gastar en el sustituto.
- Distingue el estado consultable del suceso que lo modificó. Un movimiento del marcador, un texto nuevo o la apertura de una pantalla no demuestran un cambio de misión. Modela, cuando existan, descubrimiento, aceptación, avance, cierre, fallo y nueva disponibilidad. Si se puede completar antes de aceptar, resuelve según el mundo actual sin exigir repetir. En juegos sin misiones aplica la distinción entre estado y suceso a rondas, desbloqueos o sistemas equivalentes.
- Al confirmar un cambio, publica en orden la tarea y etapa, el cambio, su resultado y un identificador de ocurrencia o revisión. Si un acto cierra A y habilita B, conserva ambos hechos, incluso en el mismo paso. Una recompensa se concede una vez, aunque se interrumpa la escena. Al reabrir, cargar o reconectar reconstruye el estado y evita celebrar o cobrar de nuevo. Permite repeticiones legítimas en una instancia nueva.
- En Faro, dos fuentes de madera podían intercambiarse como destino con la misma tarea. Reparar y responder compartían el faro. Usa los dos casos inversos en pruebas. Añade cierre sin sucesor, tarea opcional, evento simultáneo con daño y carga o reentrada cuando existan.

## Pausar por causa

En local deriva la pausa de la pila de menús, los diálogos modales y las causas externas activas. Al salir de una, conserva las demás. Vacía entradas sostenidas y acciones pendientes de juego al cambiar de contexto. Los cambios explícitos de un menú, como equipar, siguen disponibles. Verifica en conjunto con [runtime](../../rive-runtime/references/runtime-notes.md) que restaurar no produzca daño, cobros ni saltos de simulación.

Distingue el reloj físico del mundo, el de lectura y el tiempo activo de la [rúbrica vigente](../../rive-games/references/complejidad.md). Una elección puede ser la acción principal de una aventura aunque el mundo esté detenido. Documenta qué actividad mediste. Excluye pausas y esperas artificiales, incluido prolongar el revelado para sumar tiempo.

Si el mundo es compartido, prueba volver de un menú tras un cambio ajeno. Por ejemplo, otro cliente recoge la última pieza o cambia la ronda. Revalida el objeto y la etapa con el servidor antes de confirmar la orden pendiente. Un recurso solo se consume una vez y el aviso se ajusta al resultado autorizado.

## Colisiones y estados

- Comprobado en Windows con Rive CLI 1.16.0 y Luau: un intervalo de invulnerabilidad evita descontar dos vidas en un solo choque. Separa la zona de colisión de la silueta decorativa.
- En Estación, tres atacantes separados en profundidad se tapaban al perseguir el centro de la cámara y uno atravesaba el pupitre. Se abrió el frente en horizontal y se inició el rodeo antes del mueble. Con la misma proyección de la mira se verificaron más de 60 px entre centros vecinos en la posición de prueba. Comprueba la oclusión por punto de impacto. Tras el pupitre, el disparo al torso quedó bloqueado y la cabeza seguía visible.
- Prueba una ruta ganadora y otra perdedora, además de pausa y reinicio. Arrecife verificó seis variantes de recorrido con una simulación que apuntaba a la siguiente perla.
- Si un piloto automático se atasca solo a baja frecuencia, compara su radio de llegada con medio paso. En Faro, a 5,6 unidades/s y 15 Hz, el piloto oscilaba en torno a un árbol porque el radio de 0,16 era menor que medio paso (0,187). Con `math.max(.16, 2.9/fps)` como tolerancia del piloto, completó la ruta a 15, 30 y 60 Hz sin cambiar el radio de interacción del juego.
- En Luau, el analizador mantuvo el tipo literal del estado anterior tras una función que mutaba la partida. Devolver el nuevo estado como `string` desde la función de avance permitió distinguir victoria y derrota sin forzar tipos.
- En Estación con Rive CLI 1.16.0, para `dx: number?` la rama `if dx == -1 or dx == 1 then dx` conservó el tipo opcional y falló al negar el resultado. Devolver los signos explícitos con `if dx == -1 then -1 elseif dx == 1 then 1 else ...` eliminó los cuatro errores al compilar la misma ruta. La prueba de ejecución pasó en ambas versiones.
- En Faro con Luau estricto y Rive CLI 1.16.0, `ipairs(p.enemigos)` con `p: any` funcionó en un recorrido y produjo elementos `unknown` en otro. Si falla el acceso a campos, declara el tipo del elemento y tipa la colección al recorrerla. Con `ipairs(p.enemigos :: {M.Enemigo})` e `ipairs(fila.coste :: {Coste})`, `--verify` pasó de 14 errores a cero.

## Valle · decisiones y desplazamiento

- Antes de aplicar una elección por identificador, comprueba que el diálogo siga abierto y que la opción esté en la lista actual. El banco rechazó comprar en la noria, repetir una reparación ya cobrada y confirmar de nuevo una presa resuelta. Retroceder dejó la decisión sin resolver en las tres rutas.
- Para desembarcar, una celda libre puede pertenecer a un islote sin salida. Marca la tierra conectada a pie con el inicio, busca destinos en esa zona y verifica la colisión de los pies con los obstáculos actuales. Se comprobaron ocho rumbos desde 3099 centros navegables. Los 7110 desembarcos admitidos entre 24 792 intentos tenían camino de vuelta sin mejoras.
- Si el piloto se detiene junto a un muro, comprueba la holgura de los centros de celda respecto al paso de simulación. En el mercado, con pasos de 1,45 px, se descartaron en el planificador los centros cuyas esquinas a ±3 px chocaban. Se completó la ruta a pie y con botas sin tocar la colisión del juego.
- Prueba una táctica única contra todas las variantes. En el modelo inicial de la crecida, usar solo la bomba salvaba a las seis familias en los tres repartos. Con dos cargas, el banco de juego confirmó que deshacer devuelve una carga, insistir con la bomba pierde en la tercera ronda del reparto doble y combinar defensas permite salvar a todos en las tres ramas.

## Recorridos de Vuelo · Rive CLI 1.16.0

- Una puerta obligatoria puede franquearse por inercia. Para contrastar el diseño, parte del centro anterior a velocidad de crucero, suelta los mandos y simula la deriva. Anota una sola maniobra si se pierde la alineación, se exige otra velocidad o hace falta una herramienta. De 384 pasos, 379 cumplieron alguna condición. Un compañero cedía el paso en uno de los cinco restantes. El ensayo distingue exigencias del recorrido y pulsaciones reales de un piloto que se anticipa.
- Para reproducir el piloto en `--commands`, registra los pasos ya completados al cambiar cada tecla, incluidas las liberaciones. Reserva un paso por transición y emite `advance` solo en los huecos. En el primer vuelo, las 57 transiciones coincidieron con la simulación dentro del redondeo a centímetros. Si Luau marca `unknown` al pasar muchos valores a `string.format`, redondea las coordenadas y usa `table.concat(datos, ",")`. En dos vuelos por la misma ruta se exportaron 58 y 56 filas sin los diez errores de tipo.
- En `--test`, seis pilotos de unos 3450 pasos juntos rebasaron el plazo de 2000 ms de un caso. Con un piloto por `t.case` pasaron 24/24. Para un recorrido continuo, un banco privado compartió una variable de partida entre los casos de `t.group`, comprobó el índice de ruta al entrar en cada caso y completó 24 vuelos en orden tras 83 110 pasos a 60 Hz. Mantén independientes las pruebas que puedan ejecutarse sueltas.

## Pruebas de economía en Puerto

- En la CLI 1.16.0, `t.group` recibe una función sin argumentos y `t.case` inyecta `expect`. Al pasar una acción con dos retornos directamente a `expect`, Luau enviaba también el mensaje de interfaz. Guarda el primer valor con `local ok = E.accion(p, "mejorar", 2)` y luego comprueba `expect(ok).is(true)`. Pasaron los siete casos iniciales de economía.
- El mismo escenario simulado durante 180 segundos a 15, 30 y 60 pasos por segundo produjo 10 cobros en las tres variantes. Compara estados finales tras el mismo tiempo simulado.
- Compara los créditos por segundo de las rutas al inicio y con más muelles desarrollados. Un vuelo con mayor cobro puede tardar demasiado para ser rentable. En Puerto, cambiar de ruta justo antes del cobro reinicia la fase y evita cobrar la tarifa larga tras esperar solo el vuelo corto.
- Prueba la victoria desde el saldo inicial. En Puerto, una estrategia que reconsideraba las compras cada tres segundos alcanzó el objetivo dentro de la ventana de cuatro a seis minutos. El proyecto integrado pasó los diez casos de economía.
- Si hay modo libre, continúa después de la victoria, agota las mejoras y revisa los objetivos y botones. Comprueba que no pidan comprar mejoras imposibles. Cubre también la vuelta a una partida nueva.

## Sesiones largas

- En una simulación determinista sin dibujo, registra el tamaño máximo de cada colección y distingue los eventos acumulados de los objetos activos. En 216 000 pasos por escenario a 60 Hz (una hora simulada), Puerto conservó cuatro muelles en ambos escenarios. La partida inicial sumó 200 cobros y la desarrollada a 2× completó 2580 vuelos. Órbita registró como máximo 16 cruces y Arrecife, 12 objetos y 9 puntos de estela.
- Rive CLI 1.16.0 ejecuta los `*_test.luau` al abrir el proyecto. Simular una hora añadió entre 262 y 821 ms al intervalo entre el fin de la compilación y el de las pruebas en Puerto, Órbita y Arrecife. Deja un caso breve por defecto y usa una constante para activar la prueba larga bajo demanda.

Vidas, puntos y tolerancias de colisión dependen del diseño de cada juego.


## Valle · ediciones y consecuencias persistentes

- Comprueba un traslado durante el guardado y al intentar soltar sobre una casilla ocupada. En la finca de Valle, la posición original sigue vigente hasta que se confirma un hueco válido. Cerrar el catálogo y recargar conserva la pieza y su ubicación. Moverla con las veinte plazas ocupadas mantiene veinte marcas.
- Prueba el mismo encargo desde los dos lados de una decisión reversible. Una entrega de lana en Valle dio sucesivamente 4, 3, 4 y 5 habas al regar, desviar el agua, sumar el colmenar y volver a regar. Repetir la entrega durante su efecto conservó la lana. En otra ruta, salvar a todas las familias tras perder el muelle todavía costó dos tablas al navegar. Compara el uso de la recompensa aunque dos victorias muestren la misma pantalla.
