# Señales y texto durante la partida

**¿Qué haría que alguien se acercase antes de conocer el botón? ¿Qué podría predecir antes de pulsarlo? ¿Cómo sabrá qué cambió y qué puede intentar después?** Resuelve estas preguntas allí donde se juega. Mantén la sorpresa cuando descubrir la solución sea parte del reto.

## Un mismo acuerdo desde el boceto

El orquestador asigna una escena por cada **decisión distinta** que pueda confundir, tener consecuencias o definir el tono. Agrupa repeticiones. UX, textos y quien implementa el HUD intercambian una fila breve o su equivalente en el encargo compartido. Trabajan sobre la misma versión.

Reutiliza la escena de arranque de guion, ambientación e IA. Para un cambio de tono añade qué se espera que sienta el jugador, con qué decisión y cómo se advertiría un desvío. Si interviene un NPC, anota qué percibe, qué intenta y cómo puede el jugador anticipar o alterar el resultado. Puede seguir siendo un misterio qué hay detrás de una puerta mientras quedan claros el modo de escuchar y el riesgo de abrirla. En la revisión distingue confusión sobre el control, incertidumbre intencional y emoción declarada.

| Momento y presión | Qué puede verse u oírse antes | Blanco, entrada, texto exacto o ∅ | Cambio confirmado y respuesta | Si se lo pierde | Conducta que lo demostraría |
| --- | --- | --- | --- | --- | --- |
| Dos vagones juntos, uno averiado | Escapan chispas de una rueda. Se ilumina la pieza al dirigir la mirada | El contorno sigue a esa rueda. Al alcance, «{control} Cambiar rueda» | Cesa el roce, gira el eje y se consume una pieza. Tras el golpe del cierre suena la señal de salida y se abre la barrera | El panel del convoy conserva el estado y el destino | Identifica la avería antes del botón, elige el vagón correcto y arranca sin otra explicación |

- **UX** identifica la primera duda y el ensayo seguro. **HUD** muestra la escena previa, qué recibe el foco y qué se retira al cambiar de blanco. **Textos** quita lo que se deduce, aporta voz, propósito y consecuencias ausentes, y comprueba que una indicación tenga referente.
- **Reglas** confirma identidad, alcance, requisitos y eventos. **3D** aporta anclaje y visibilidad si corresponde. **Runtime y sonido** acuerdan prioridad, momento y recuperación. El orquestador resuelve discrepancias y asigna un editor por archivo. Si falta una señal, devuélvela a su responsable antes de encargar otra frase.

## Criterios de apertura y accesibilidad

1. **Situar.** Si hay historia, presenta al inicio quién actúa, qué ha cambiado y por qué interesa el primer gesto, mediante una escena, acción o réplica breve. Permite omitir y recuperar la premisa, incluso si se salta al primer personaje. En juego libre sin trama presenta una oportunidad de juego.
2. **Descubrir.** Separa lo que orienta al destino de lo que invita a actuar aquí. Haz reconocible cada familia útil antes de exigir precisión o proximidad. Ilumina al candidato con una señal local que cambie de forma o contraste. Al alcance, verbo y control corresponden al objeto que recibirá la acción. Diferencia bloqueado, agotado y decorado. No resuelvas un secreto por anticipado.
3. **Economizar.** Deja que escena, efecto y HUD expliquen lo observable. Sin blanco válido ni dato útil, retira la invitación. Evita avisos sin referente o repetidos. Protege intención, voz, cantidades, riesgo irreversible y equivalentes accesibles. Si un salto se entiende por su impulso, basta mostrarlo. Si gasta la última carga e impide volver, avisa **antes** de saltar.
4. **Conversar.** Todo cuadro de diálogo empieza con revelado progresivo. Un gesto termina de mostrar el fragmento y otro nuevo avanza. Impide arrastre a opciones. Permite ajustar el ritmo y solicitar lectura inmediata. Los datos necesarios para decidir se muestran completos antes de poder confirmar. Los subtítulos siguen el habla.
5. **Entender el cambio.** Distingue progreso, cierre y nueva posibilidad por el cambio de estado de la tarea. Muestra primero qué terminó y después qué se habilitó. Acompaña cada transición de misión con una señal sonora distinguible y una visual suficiente en silencio. Conserva el resultado y el rumbo consultables. Si no hay sucesor, deja claro el final o el juego libre.
6. **Interrumpir.** En local, abrir cualquier menú o minimizar pausa el mundo automáticamente. El propio menú permite regresar y consultar los controles. Evita un botón de pausa extra. Con reloj compartido, deja claro qué sigue corriendo y cómo se vuelve sin enviar acciones involuntarias.

## Aceptación

UX, textos y HUD revisan **la misma secuencia integrada en movimiento**, desde antes de la decisión hasta su efecto, con sonido y en silencio. Reglas y runtime verifican que cada cambio se produzca una vez. Incluye el error más probable, dos acciones plausibles, interrupción y regreso. Protege la amenaza urgente y permite recuperar lo aplazado. Para una discrepancia de bajo coste contrasta la escena con y sin el texto. Conserva siempre la advertencia antes de una pérdida.

Además del recorrido experto, aplica la [prueba de primer uso](../../rive-ux/references/pruebas.md). Si conocer de antemano el blanco, la tecla o el camino es la única explicación del éxito, falta evidencia de descubrimiento. Registra conducta observada, ayuda recibida y límites. Una captura aislada deja el ritmo pendiente. Una ejecución muda deja el audio pendiente. Si falla una condición, corrige en su capa y repite desde el estado previo.
