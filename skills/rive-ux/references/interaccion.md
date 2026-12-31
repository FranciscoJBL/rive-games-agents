# Cómo se controla y se percibe

## Sigue una acción de principio a fin

Determina qué recibe la entrada en cada momento. Distingue el objeto seleccionado, el control que tiene el foco y lo que queda bajo el puntero. Define cómo se entra en un panel, qué sigue avanzando, cómo se cancela y dónde continúa el jugador. Si la selección deja de existir, busca un destino próximo y válido.

Comprueba los dispositivos previstos y declara cualquier tramo que exija cambiar de dispositivo. Un atajo para elegir una unidad no implica que se pueda dar la orden con ese teclado. Usa estas pruebas donde correspondan.

| Entrada | Situación que revela barreras |
| --- | --- |
| Teclado | Navega, activa, cancela y vuelve al juego sin ratón. Abre un menú con una dirección mantenida, suéltala y reanuda. Busca movimiento residual y activaciones dobles. |
| Mando | Sigue con la cruceta el orden espacial entre grupos y bordes. Vuelve desde un submenú al control que lo abrió. Comprueba que la acción de confirmar no se propaga y que un eje en reposo no cambia el foco. |
| Ratón | Distingue apuntar de pulsar y arrastrar. Prueba el borde visible, soltar fuera y un pequeño movimiento tras cerrar un panel. Si el puntero gobierna al personaje, evita que el clic de inicio también dirija el primer movimiento. |
| Táctil | Ensaya con el dedo tapando el blanco, junto al borde y sobre dos objetivos cercanos. Distingue tocar, deslizar y cancelar. Da acceso a los datos que en escritorio aparecen al pasar el puntero. |

Al alternar dispositivos, comprueba que las indicaciones coincidan con la asignación activa y que el ruido de un eje o del ratón no robe el control. Si hay combinaciones simultáneas, pulsaciones rápidas o mantenidas, valora alternativas equivalentes que reduzcan la exigencia física. Las guías [XAG 107](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-107-input), [112](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-112-ui-navigation) y [113](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-113-ui-focus-handling) orientan la entrada, la navegación y el foco visible.

## Pausa en el contexto de la acción

En juego local, el mismo gesto que abre mapa, inventario, opciones o cualquier otro menú pone el mundo en pausa. Un diálogo modal de lectura también lo detiene. Conserva una vía de menú accesible con los dispositivos previstos, incluso si no hay inventario. Evita duplicar el menú con otro icono que solo pause. Al cerrar un submenú o restaurar la ventana, vuelve al nivel anterior con su foco y su texto. Las señales pasivas de juego no son menús.

Si el servidor sigue resolviendo acciones, avísalo al abrir, protege los controles y muestra los cambios relevantes al volver. Comprueba [la política de reloj y ventana](../../rive-runtime/references/runtime-notes.md) con quien integre la escena.

## Agencia y errores

Si la opción está bloqueada, deja averiguar la causa y el requisito sin tener que activarla. Ante una acción destructiva, anticipa el alcance, permite revisar, cancelar o deshacer cuando sea viable y conserva una salida segura. Prueba dos activaciones seguidas en la misma posición. Reserva la interrupción para pérdidas relevantes. Distingue una derrota prevista de un error de entrada. Consulta [XAG 114](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-114-ui-context) y [115](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-115-error-messages).

## Accesibilidad durante la acción

Usa las [XAG](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines) como guía según plataforma y alcance. Documenta qué pudiste medir. Una inspección parcial no certifica accesibilidad.

- **Lectura.** Mide los glifos ya dibujados en la pantalla de destino, de ascendente a descendente. A 1080p [XAG 101](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-101-text-display) indica mínimos predeterminados de 18 píxeles en PC y 26 en consola. Son alturas visibles, distintas del tamaño nominal en el artboard. Prueba también la ampliación y los valores más largos.
- **Contraste.** [XAG 102](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast) recomienda 4,5∶1 para texto y elementos visuales de tamaño estándar y 3∶1 para los grandes según su tabla. Busca el fondo de menor contraste durante el recorrido. Si falla, prueba respaldo opaco o contorno y mide otra vez.
- **Canales.** Distingue estados también por forma o patrón. Para una alarma direccional, compara marca de origen y sonido espacial. Comprueba qué se pierde al silenciar y qué puede recuperarse sin visión. Dos colores o un icono más texto siguen dependiendo de la vista. Consulta [XAG 103](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-103-additional-cues).
- **Movimiento.** Con sacudidas, parpadeos y barridos decorativos reducidos, conserva una respuesta inequívoca al golpe o al cambio de estado. Revisa la cámara y el HUD juntos según [XAG 117](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-117-visual-distractions-motion).
