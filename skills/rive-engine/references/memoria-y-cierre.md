# Memoria y cierre de una sesión local

Usa esta lista al integrar cambios en dibujo, cachés, audio, persistencia y ciclo de vida. Acuerda los límites de memoria y cierre antes del primer ensayo y conserva el identificador de la versión. El mismo control protege una prueba y permite detectar una regresión.

## Prevenir

- Asigna a cada recurso un dueño, una vida útil y un límite. Anota el máximo simultáneo de instancias, pistas, voces, mallas por atlas, entradas de caché, mensajes en tránsito, guardados y copias pendientes. Prueba el máximo y el regreso al estado inicial. Comprueba la política de descarte o reutilización.
- Registra el máximo de envíos de una malla en **un mismo dibujo**, con mapa, menú y efectos a la vez. Si el visor conserva los datos enviados, usa un búfer distinto por envío y reutilízalo en dibujos posteriores. Contrasta la imagen y la pendiente con un control. Reserva con un límite ligado a la escena.
- Haz que una instancia del lanzador sea responsable exclusivamente de sus propios hijos. Evita lanzar otra copia accidental. En Windows asigna los procesos a un Job y limita los recursos con margen para guardar y salir. El cierre forzado es el último recurso y debe distinguirse del cierre normal. En plataformas sin ese mecanismo define una contención equivalente.
- En pruebas comprueba tanto la RAM física disponible como el margen de memoria comprometida. Si la máquina está bajo presión, detén la prueba de forma segura y conserva la evidencia parcial. Reanuda en condiciones adecuadas. Nunca termines otras aplicaciones para alcanzar el objetivo.
- Si hay un umbral de seguridad, separa un pico transitorio de crecimiento persistente. Conserva una reserva para una subida brusca. Advierte y guarda antes de alcanzar el tope del sistema. Informa cualquier intervención. Reiniciar, vaciar el conjunto de trabajo o bajar la calidad en secreto invalida la prueba.

## Verificar

1. Registra con reloj monótono los bytes privados y residentes de cada proceso propio y su suma **en cada muestra**. Mantén aparte GPU, capturador y otros instrumentos. Informa huecos de muestreo. Un cambio en el margen global del sistema no se puede atribuir por sí solo al juego.
2. Contrasta un control sin actividad, simulación sin dibujo, dibujo sin avance, audio silenciado y sesión normal. Alterna hipótesis de una en una. Silenciar el mezclador no implica que el dispositivo haya dejado de trabajar. Repite una ruta con y sin capturador si instrumentar cambia el resultado.
3. Tras el calentamiento compara medianas de ventanas de igual duración en la misma escena, con carga, posiciones, foco y tamaño equivalentes. Comprueba tendencia, escalones, meseta y retorno tras entrar y salir de menús. Distingue memoria retenida por el asignador de recursos vivos en aumento. No extrapoles una sesión recortada. Una duración interrumpida o sin control comparable se declara pendiente.
4. En una salida solicitada bloquea entradas, entrega el último estado por un canal ordenado y confirma el guardado atómico antes de cerrar el transporte. Distingue editor sin partida, guardado sin cambios, error de disco y confirmación ausente. El reconocimiento de una tecla no confirma persistencia. La X de la ventana puede destruir la escena antes de la solicitud. Protege también ese camino con guardado durante la partida.
5. Cronometra solicitud, desaparición de la ventana, fin del visor, fin de los lectores y fin del lanzador por separado. Prueba la X real cuando se haya autorizado una ventana, cierre desde el juego, visor bloqueado y presión de memoria simulada. Confirma que la familia propia terminó, vuelve a abrir una copia de la partida y comprueba el último cambio y el respaldo. Un corte de emergencia acotado sigue siendo un corte.

El informe distingue **causa reproducida**, **contención probada**, **estabilidad observada** y **pendiente**. Un segundo revisor contrasta las mediciones y rechaza cualquier mejora que recorte contenido, oculte una pausa o pierda progreso.

## Cuando el visor deja de leer

En Windows, un hijo de prueba que nunca leía su entrada bloqueó el envío de un guardado válido de 10 449 bytes. La comprobación con un plazo de 400 ms tardó 10 118 ms porque la escritura síncrona impedía llegar a la espera. Al pasar las escrituras a un único hilo con cola acotada, el supervisor detectó el fallo en 418 ms y conservó el archivo. Los tamaños y tiempos corresponden a ese ensayo.

Prueba un mensaje mayor que la capacidad de la tubería, una orden corta que quepa pero quede sin respuesta, un hijo que conserve lectores y un disco que rechace la escritura. Distingue encolar, escribir, recibir la respuesta y confirmar en disco. Incluye esas fases en el plazo. Drena los lectores y libera el grupo propio antes de abrir un aviso modal. Reabre la copia de prueba y comprueba tanto el último cambio confirmado como el respaldo.
