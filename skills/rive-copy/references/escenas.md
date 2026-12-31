# Escenas y personajes

## La primera escena

Cuando hay historia, da un motivo antes de pedir obediencia. Entra por una alteración concreta, su relación con el jugador y un gesto posible. Si la puesta en escena ya cuenta una de ellas, ahorra esa frase. Haz recuperable la información vigente al saltar, desviarse o volver, sin anticipar la solución. Evita repetir la premisa si el primer interlocutor puede aportar la pista siguiente.

Ejemplo de apertura posible con el mar oscuro y una ventana encendida. «Dos destellos desde el barco. Así me daba las buenas noches mi hermana Ada». Una pausa. «Llevo seis noches dejándole la luz puesta». Después puede bastar que la farera levante su lámpara. Esta propuesta ilustra un criterio. No se ha probado en Faro.

## Cuadros de diálogo con revelado progresivo

Aplica este criterio a **toda intervención en cuadro de diálogo**, incluidas las de apertura, hallazgos narrados, repeticiones y desenlace. Entrega el cuerpo por unidades de sentido, con hablante, límites de página, pausas expresivas y punto de reanudación cuando haga falta. Respeta los saltos naturales del idioma y deja lo anterior visible. Evita anticipar giros o separar una negación de su verbo. Un salto de renglón no exige otro clic.

Muestra el hablante y cómo completar la lectura desde el inicio. Deja que un gesto complete la página y otro nuevo la avance. Sin caducidad automática del diálogo interactivo. Ofrece velocidad ajustable y, por elección de quien juega, texto inmediato. Nunca hagas elegir con la consecuencia aún oculta. Si hay precio, requisito, riesgo o respuesta seleccionable, preséntalos completos al habilitar la decisión. Los menús funcionales y los avisos de peligro no se escriben letra a letra. Los subtítulos siguen la voz por fragmentos legibles y sincronizados, también cuando el audio es inaudible. Si existe narrador accesible, entrega una unidad completa una sola vez, sin releer prefijos.

Si una acción abre un relato, comprueba la cabecera cuando apenas se ven las primeras letras. En Estación, tras activar la consola, «Recepción despejada» repetía el resultado del combate y obligaba a esperar para saber si había vuelto la luz. En la segunda secuencia «Corriente restablecida» ya confirmaba la acción con solo dos letras visibles del relato.

Contrasta con HUD y UX la [implementación del revelado](../../rive-ui/references/ui-notes.md) al leer con calma, completar deprisa, cancelar a medias y volver. [Yarn Spinner](https://yarnspinner.dev/docs/unity/04-showing-dialogue/02-line-presenter/) documenta el patrón y [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/allow-players-to-progress-through-text-prompts-at-their-own-pace/) recomienda controlar el ritmo. Ninguna de estas fuentes establece una velocidad óptima universal.

## Quién tiene motivos para hablar

Busca algo que el personaje quiera conseguir de su interlocutor **ahora**. Anota qué sabe por lo que vio, qué evita admitir y qué hace mientras habla. Elige qué detalles atendería por su oficio o por su relación con la otra persona. Un acento no sustituye un punto de vista.

Ejemplo original. En un cine a punto de cerrar, Berta vuelve por una lata de película. Su hermano Leo ya vendió el proyector. El jugador puede inspeccionar el rectángulo limpio que dejó la máquina sobre la mesa.

> **Berta** —¿Y cómo veo si esta es la buena?
>
> **Leo** —La buena lleva una cruz en la tapa.
>
> **Berta** —Eso lo hacías tú. Yo cambiaba las tapas.

Antes de este intercambio conviene que se entienda qué busca Berta. La pregunta puede obligar a Leo a dar explicaciones. En lugar de decirle que está triste, deja que intente resolver el problema que acaba de crear. La réplica final sirve si cambia lo que el jugador cree sobre las marcas. Si solo hay una lata, replantea el intercambio.

Prueba a intercambiar las voces y escuchar qué deja de tener sentido. Si los dos podrían decir «Aquí guardamos recuerdos que jamás olvidaremos», vuelve al objeto, al conflicto o a lo que hizo el jugador. Si la escena necesita una pausa tras una revelación, ensaya que una mano se detenga en vez de añadir una conclusión.

## Lo que puede contar el lugar

El rectángulo en la mesa indica que falta algo. No identifica al comprador. Deja que la ausencia se deduzca si el descubrimiento importa. Si hace falta encontrar a quien compró el proyector, introduce una pista recuperable, por ejemplo un recibo de transporte con un destino. Evita repetirla en voz alta, subtítulo, objetivo y cartel a la vez por rutina. Mantén el equivalente accesible de las pistas y conserva la misma incertidumbre en todos los canales.

Una nota opcional admite otro ritmo. «Leo, si vas a vender las butacas, aparta las dos del fondo. Esas ya las pagamos» puede sostenerse por la relación que revela. Comprueba la firma, la fecha y quién podía saberlo. Permite que el lector se quede si ese es el placer del hallazgo.

## Opciones y consecuencias

- Si quien juega elige **palabras**, la frase pronunciada debe respetar su tono y compromiso. Si elige una **intención**, «Preguntar por la venta» no autoriza una acusación. No escondas una promesa, un gasto o una traición dentro de «De acuerdo».
- «Pedirle la dirección» y «Guardar el recibo sin decir nada» pueden llevar al mismo destino y distinguir la relación. No anuncies dos rutas de campaña si solo cambia la réplica. Si callar es una acción o hay un límite de tiempo, distingue dejar pasar el turno de pausar o cancelar.
- Ensaya las ramas desde lo que **ya** sabe el personaje. Tras conocer la dirección, «¿Quién se lo llevó?» puede seguir siendo válida y «¿Adónde se lo llevaron?» quizá no. Comprueba también si el jugador encontró la información sin hablar con nadie.

## Reacciones que se repiten

Para cada intervención frecuente, identifica el detonante, las condiciones que la invalidan y cuándo puede volver a sonar. Usa solo hechos que el juego recuerda. Si hay varios candidatos, elige el más específico que todavía sea cierto y pertinente.

| Momento | Posible intervención de Leo | Cuándo descartarla |
| --- | --- | --- |
| Berta toma la primera lata y Leo sigue presente | «Mira si tiene una cruz». | Leo ya sabe que las tapas están mezcladas. |
| Berta confirma que cambió las tapas | «Entonces habrá que verlas todas». | Ya encontraron la película o no existe forma de verlas. |
| Vuelve a abrir el cajón | El cajón suena. Leo calla. | Si hay una pista nueva, valorar otra reacción. |

Si un peligro corta la conversación, prioriza la señal urgente. Al volver, recupera la información imprescindible por una vía que siga teniendo sentido. No reanudes una orden caducada ni repitas una confesión cada vez que se cruza la puerta. Prueba interrupción antes de la palabra clave, salida de la zona, reentrada, salto del diálogo y carga de partida cuando existan.

## Voz, subtítulos y sonidos

Lee el diálogo en su tiempo disponible y a la vez que se ejecuta la acción. Comprueba el audio definitivo si lo hay. Corta en unidades de sentido, conserva la negación junto al verbo y evita adelantar un giro por mostrar la frase entera antes de tiempo. Identifica a quien habla cuando cambia y explica la procedencia de sonidos importantes fuera de plano. «[Gira una llave a la izquierda]» conserva una pista. «[Leo abre el almacén]» revelaría demasiado si el sonido no permite saber quién es.

Con UX y UI, revisa el resultado sin sonido, en la situación con más voces simultáneas y con la escala de lectura mayor prevista. Comprueba que se distingan diálogo, señales y objetivos durante el movimiento.

Consulta [los casos de producción, apartados 5 y 6](evidencia-juegos.md), si necesitas justificar una intervención del entorno o del diálogo. [Xbox XAG 104](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-104-subtitles-captions) distingue subtítulos de habla y descripciones de sonidos relevantes.
