# Casos de revisión

Ejercicios basados en las reglas y cadenas de tres juegos. Las dos últimas observaciones de Puerto se reprodujeron en Rive CLI 1.16.0. Las propuestas editoriales quedan por probar en cada versión. Los ejemplos se entienden sin tener instalados estos juegos.

## Arrecife · dejar una frase en paz

**Objetivo.** Darle voz propia a la portada. Un pez recoge perlas y pierde un corazón al chocar con un erizo sin protección. La portada muestra ambos objetos, el marcador cuenta perlas y la partida termina al reunir la cantidad objetivo.

**Lectura.** «Recoge 12 perlas y esquiva los erizos» ya explica qué buscar y qué evitar. La cifra procede de la misma meta que la victoria en `partida.luau` y el contador de `juego.luau`. Conservarla. «¡Ay, las púas!» al perder sí tiene un momento propio. «Otra vez» encaja con un reinicio inmediato. Cambiarlo por «¡Zambúllete en una nueva aventura!» cubriría de entusiasmo una acción conocida.

**Ensayo.** Revisar la secuencia con el primer golpe y la burbuja protectora. Probar sin aviso de daño si el corazón y la respuesta del pez ya explican el golpe de forma perceptible. Si se interpreta la burbuja como un objeto que hay que recoger, probar una señal más clara con UX o «La burbuja te protege» en una ayuda recuperable. Contrastar con la siguiente colisión, dentro y fuera de la protección.

## Órbita · distinguir pasar de puntuar mejor

**Objetivo.** Aclarar cuándo cuenta cruzar un aro. En `ruta.luau` el paso cuenta si el centro de la nave queda a una distancia de hasta 2,15 del centro del aro. Hasta 0,85 mejora la puntuación base. La meta es acertar al menos 12 de 16. El quinto fallo hace imposible ganar.

**Lectura.** «Coloca la mira en el centro de cada aro» aconseja una buena trayectoria, pero puede sugerir que centrar es obligatorio. Si hay esa confusión, ensayar «Cruza al menos 12 de los 16 aros» y «Apunta dentro del aro. El centro da más puntos». Mantener las cantidades vinculadas a las reglas. Reservar las distancias internas para pruebas. En pleno vuelo, contrastar «BIEN», «CENTRADO» y «FUERA» de `cabina.luau` antes de proponer más explicación.

**Ensayo.** Comparar un paso descentrado válido, otro centrado y un fallo. Pedir que se distinga fallo de pérdida de bonificación. En el quinto fallo, «Inténtalo de nuevo» junto a «REINTENTAR» repite una invitación. Probar «Con cinco fallos ya no llegas a 12» si se necesita explicar el final anticipado. Recalcular el límite si cambia la ruta. Con cuatro fallos aún se puede ganar.

## Puerto · antes y después de una decisión

**Objetivo.** Reducir el texto del panel sin ocultar el coste de una decisión. A partir de nivel 2 se puede cambiar la ruta de un muelle. `economia.luau` pone a cero el avance de ese vuelo al cambiar. El resto del puerto sigue funcionando.

**Lectura.** Conservar junto al botón la diferencia por minuto y «Cambiar reinicia el vuelo» de `interfaz.luau`. El texto importa antes del cambio. Si se entiende al ver la nueva ruta y el avance a cero, abreviar o quitar la confirmación posterior. El impulso, en cambio, añade un 34 % del ciclo y comparte la espera entre muelles. «Cobra ahora» sería falso cuando no se completa el vuelo.

**Ensayo.** Seleccionar otro muelle con el impulso en recarga. Comprobar si se espera una recarga independiente. Probar «Impulso compartido» y la espera restante, con acceso a la explicación sin pasar el puntero. Volver a intentarlo cuando esté listo. Probar el cambio de ruta justo antes de cobrar y justo después. Pedir que se anticipe qué se pierde en cada caso.

### Reproducido en Puerto · un consejo que llega tarde

Subir el primer muelle a nivel 2 con los $180 iniciales cuesta $150. Antes del primer cobro, una vez desaparecido el aviso de mejora, el juego aún dice «Toca otro muelle para construir». El saldo es $30 y el muelle más barato cuesta $100. El consejo de `interfaz.luau` depende de que aún no haya vuelos cobrados. No comprueba si queda una obra asequible.

**Propuesta pendiente.** Mostrar el consejo solo si hay una obra disponible que se pueda pagar. Si ya se ve la cuenta atrás para cobrar, probar silencio. Si hace falta aclarar la espera, «Cobras al despegar». Volver a ensayar al abrir un segundo muelle en vez de mejorar el primero. Verificar que la sugerencia sea posible en las dos rutas iniciales.

### Reproducido en Puerto · dos formas de decir cuánto falta

A velocidad 1× sin intervenir, los $180 del saldo inicial más tres cobros de $23 dejan $249. La primera mejora de servicios cuesta $250. En una vista de 1280 × 720, tras `advance 1` y `advance 54s`, `pointer move@1086,650` muestra «Te faltan $1 para esta mejora.» y `pointer click@1086,650` muestra «Faltan 1 créditos.». El saldo sigue en $249 y los servicios en 0/3. El consejo de `interfaz.luau` y el rechazo de `economia.luau` usan dos redacciones independientes.

**Propuesta pendiente.** Resolver las dos vías con el mismo criterio de singular y plural. Al segundo cobro, «Te faltan 24 créditos». Al tercero, «Te falta 1 crédito». Al cuarto debe desaparecer el bloqueo. Incluir el caso en que el cobro llega mientras el aviso anterior sigue visible. Comprobar que la cifra sigue siendo cierta al leerla.

## Faro · combinaciones de estados

**Una primera visita después del final.** Al completar la historia antes de hablar con Ema, el diálogo del desenlace ocultaba la entrega del tónico de bienvenida. Se conservó la réplica del final y se añadió «Toma, te guardé un tónico.» si era la primera visita. En pruebas de texto con las reglas del juego, los seis órdenes de las huellas y los dos finales dieron las menciones debidas al visitar por primera vez a Ema y a Nico, que entrega tres monedas.

**El panel tapa al personaje.** Tras elegir azul mar, «Cambiar capa / Musgo» solo nombraba el color siguiente. Se separaron «Capa · Azul mar» y «Cambiar a musgo». La prueba recorrió las cuatro variantes de capa, sombrero y techo, comprobó el estado actual y la acción siguiente en cada fila, incluida «Quitarse el pañuelo», y verificó la vuelta al inicio del ciclo.

## Vuelo · entrega y relectura

**Dos líneas que se leen juntas.** «ENTREGADO» sobre el título «El mantel» podía sugerir que se entregaba el mantel. En la escena llegaba una saca y, como respuesta, izaban el mantel. «SACA ENTREGADA» cupo sobre el título a 1280 × 720. La ambigüedad se detectó en revisión editorial.

**Una felicitación que da otra orden.** Contrasta la frase del compañero con los mandos visibles en ese mismo cuadro. En el vuelo 7, «Toma impulso» coincidía con «Máx. 34 m/s · Mantén B». Se cambió por «¡Bien frenado!», que reconoce la maniobra aun cuando la reserva de energía ya esté llena.

**Un diario que reconstruye el pasado.** Guarda cada carta al recibirla y compara su relectura después de elegir el desenlace. Cambia una decisión por vez para detectar si una respuesta tardía reescribe una carta previa. Con seis elecciones binarias coincidieron las 1536 relecturas del módulo (64 historias de 24 cartas) y cada uno de los cuatro epílogos apareció 16 veces.

## Valle · qué ocurrió y quién lo hizo

**Una obra antes del encargo.** El jugador podía apuntalar la galería antes de conocer a Bruno. Consultar solo si estaba abierta atribuía la obra al cantero y anulaba el trato. Separar la obra y el acuerdo permitió ofrecer un intercambio distinto al llegar después. Se probó hablarle con la obra hecha, primero sin el pez y luego con él.

**Volver a una decisión cerrada.** Dos canales abiertos podían deberse a una reparación anterior al reparto. Conserva la elección final por separado. En las tres ramas, al reconstruir el desenlace desde las banderas, volver a la presa y pedir otra confirmación devolvieron el mismo texto que el cierre de esa rama. Cuando la rueda quedó detenida también se retiró la oferta de curación de Elia.

**Una recompensa cambia la promesa.** El cesto añade un pez por captura. Al elegir el estero con el cesto activo se pasa de dos a tres peces, así que «duplicar» ya no vale. Se cruzaron ambos órdenes con cada desenlace y se comprobó el rendimiento al terminar la pesca. Revisa también la confirmación y el diario reconstruido.

## Qué registrar en futuras iteraciones

Añade aquí solo hallazgos reproducidos de escritura. Indica el estado mínimo que los provoca, la línea exacta o la ausencia de señal, el efecto observado, la solución comprobada y cómo repetir la prueba. Distingue una discrepancia demostrable en las cadenas de una interpretación observada en jugadores. Actualiza el caso pertinente si cambia una regla y evita guardar datos personales, rutas privadas o impresiones sin contrastar.
