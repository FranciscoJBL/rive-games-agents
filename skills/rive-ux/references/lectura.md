# Qué mostrar durante la partida

## Primero, localiza la decisión

Detén la secuencia justo antes de actuar. Señala dónde está el objetivo, de dónde llegará el siguiente cambio y hasta cuándo el jugador puede rectificar. Vuelve a verla en movimiento. Si un aviso llega cuando ya era imposible esquivar, la primera opción es anticipar la señal.

Usa estas heurísticas según la tarea. Un mismo juego puede pasar de persecución a planificación al abrir el mapa.

| Necesidad del jugador | Composición que conviene probar | Riesgo que hay que comprobar |
| --- | --- | --- |
| Corregir el rumbo ahora | Relaciona mira, destino y trayectoria en el mundo. Deja libre el espacio por el que entrará el próximo obstáculo. | Un marcador opaco oculta el borde. Una flecha atraviesa un muro y sugiere un camino imposible. |
| Vigilar una reserva | Mantén una referencia estable en el HUD. Señala cerca de la acción el cambio de umbral que exige reaccionar. | Un destello se pierde o una alarma continua deja de distinguir un daño nuevo. |
| Elegir dónde invertir | Vincula el objeto seleccionado con su panel. Alinea valor actual y previsto, coste, saldo y unidad temporal. Separa efectos locales y globales. | Una ganancia por viaje mayor puede rendir menos por minuto. Una previsión puede confundirse con un cobro. |
| Volver después de una interrupción | Conserva selección, escala y objetivo vigente. Permite consultar el último cambio relevante. | El mundo siguió avanzando y el plan anterior ya no es viable. |

**Prioriza por consecuencia y plazo.** Si coinciden peligro, bonificación y nuevo objetivo, pregunta cuál aún permite actuar y cuál se puede recuperar. Por ejemplo, conserva la trayectoria del peligro, suma los cobros repetidos al saldo y deja el detalle en la consulta existente. Si los cobros financian una defensa urgente, haz visible que ya se puede comprar. Evita abrir un panel por cada evento.

**Escoge la representación.** Una silueta puede bastar para reconocer un aliado. Una barra sirve para apreciar tendencia o cercanía al límite. Si el jugador debe decidir si le alcanza para comprar, muestra también la cifra y su unidad. Reserva tamaño, contraste y movimiento para guiar la mirada. Prueba una capa fija cuando la perspectiva, la distancia o las oclusiones hagan desaparecer el dato del mundo.

**Orienta sin resolver.** En exploración, deja ver un hito reconocible desde otra entrada y una referencia al recorrido anterior. Al fallar un giro, comprueba si se puede volver a situar. Para una entrega contrarreloj, considera marcar el próximo desvío transitable. Si encontrar la ruta es el reto, ofrece la pista graduable cuando proceda. [XAG 109](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-109-objective-clarity) propone objetivos consultables y ayudas direccionales opcionales.

**Cuando el destino está cerca.** Al empezar Faro, el rombo del objetivo y la flecha del jugador se solapaban en el minimapa de la isla. Se distinguieron al desplazar solo el rombo unos píxeles en la dirección real del destino y dejar un punto en su posición exacta. Compara la misma partida en el minimapa y en el mapa ampliado. Comprueba que el desplazamiento quepa dentro del borde.

## Qué respalda estas decisiones

- [Peacocke y colaboradores](https://doi.org/10.1016/j.entcom.2018.01.003) aislaron cuatro tareas en un juego de disparos en primera persona. La munición se leyó mejor en el espacio del juego y la salud en el HUD. La línea que revelaba el camino ayudó a recorrer el laberinto. Esos resultados miden rendimiento en esas tareas y dejan abierta la experiencia de descubrir una ruta.
- [Caroux, Le Bigot y Vibert](https://doi.org/10.1177/0018720811400600) estudiaron obstáculos que ascendían. La posición de la puntuación cambió la exploración visual. En el segundo experimento mejoró el desempeño al situarla junto al borde de anticipación, fuera de la zona de juego. El borde pertinente depende de la dirección del movimiento.
- [Lewis y colaboradores](https://escholarship.org/uc/item/3f69f8s4) asociaron la distribución espacial de las acciones con la victoria en partidas competitivas de estrategia. Es un indicio indirecto de atención. En gestión, prueba si el jugador puede advertir un problema en otra zona mientras compara opciones, sin dar por hecho que necesita un minimapa.
