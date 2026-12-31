# Pruebas de conducta y notas de Luau

## Dos micropruebas de diseño

- **Búsqueda.** Haz sonar un golpe en A y conserva el silencio en B. Solo en A debe el centinela investigar el origen. Mueve al jugador a cubierto sin emitir otra pista. El centinela debe agotar la búsqueda y volver a su ronda sin seguir la posición oculta. Un desvío automático por un obstáculo solo demuestra navegación. Para comprobar adaptación, conserva el golpe y varía si ya hay otro guardia investigando. Observa si el primero decide proteger la salida en vez de duplicar la búsqueda.
- **Reparto.** Con el mismo inventario, una repartidora recibe dos pedidos equivalentes en A y ninguno en B. Solo en A debe reservar la carga y salir a repartir. Repite A cambiando solo qué destino recuerda haber encontrado cerrado. Comprueba el cambio de prioridad. Retira el pedido elegido en tránsito y vuelve a ofrecerlo. Debe liberar la reserva y poder retomarlo sin duplicar la entrega.

## Durante la implementación

Tipa las colecciones de NPC en Luau y comprueba la compilación además de las pruebas. Usa el reloj del mundo. En local, pausa a mitad de una intención y reanuda sin adelantar el desenlace. Prueba reinicio, objetivo eliminado, atasco y competencia simultánea. En red revalida al volver según la autoridad acordada.

Acota búsquedas, historiales y trazas. Libera referencias y reservas al retirar actores. Repite con distintas frecuencias y la población máxima prevista. Mide el coste por paso y el máximo de objetos vivos tras varios reinicios. Pide a runtime comprobar tiempo de cuadro y memoria del proceso en el juego integrado.

## Estación · Rive CLI 1.16.0

Tres atacantes que perseguían el centro se tapaban pese a estar separados en profundidad. Uno atravesaba el pupitre. En `partida.luau`, `formacion` reparte el frente y `flanquear` inicia antes el rodeo. En `partida_test.luau`, «El grupo abre el frente y los buzos rodean el pupitre» comprueba tras 9 s a 30 Hz más de 60 px entre centros vecinos con la proyección de la mira. Otra partida ensaya 53 pasos en diagonal y 65 de frente a 60 Hz y comprueba el desvío lateral. Usa la cámara y los obstáculos del juego al juzgar si una maniobra se entiende. Las distancias de este caso son específicas de esa escena.

## Vuelo · acciones breves

Al consultar la maniobra después de una reparación, Mar ya había vuelto a escoltar. Comprueba la intención antes de consumir el recurso y el efecto después. En el caso 06 de tráfico se observó «reparar» al paso 48 a 60 Hz y cinco pasos después se verificaron el casco y el gasto del repuesto. Una segunda avería quedó sin reparar. Con el mismo daño a 50 m/s, Mar esperó hasta reducir la velocidad a 39 m/s.

## Valle · persecución y regreso

- Un objetivo más rápido puede aumentar la distancia aunque su perseguidor avance. Roque pasaba a «esperar» a los 1,4 s. Al medir su desplazamiento efectivo tras resolver las colisiones, siguió a la anguila y abrió una vez la rejilla. Con el mismo canal abierto, inmovilizar solo a la anguila detuvo a Roque.
- Un jabalí quedaba inmóvil al investigar un ruido lejano porque el ahorro de simulación confundía llegar a la pista con volver a la guarida. Se exigió que estuviera en casa sin alarma ni ataque. Al alejar al jugador, el animal investigó el origen del ruido y a los 6 s ya estaba de vuelta.
- Tras cruzar el río, el perro seguía a 94,87 px del jugador al silbar y esperar 12 s. Si ya acompaña al jugador al embarcar, trátalo como pasajero y reutiliza la salida transitable validada al atracar. En la misma orilla sin puente cercano, el perro volvió a quedar visible a menos de 40 px.
- Si retirarse aleja al NPC del umbral de alarma, el propio movimiento puede hacerlo volver al peligro. Bruno alternaba varias veces entre trabajar y refugiarse. Desde el refugio se mantuvo la vigilancia de la zona de trabajo. Se comprobó una sola retirada y un solo regreso tanto al calmarse el jabalí como al derrotarlo.

- Separa compromiso, efecto y recuperación al probar una intervención. A los 11 segundos el silbido ya había hecho salir a Tilo en defensa de Nube. A los 16 segundos era visible quién huía según se hubiera silbado o no. Ocho segundos más tarde, Nube había vuelto al comedero. Mirar solo el inicio o solo el final ocultaba la decisión.
