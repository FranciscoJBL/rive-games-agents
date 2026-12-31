# Notas de campo · UI 2D e interacción

## Controlar la atención antes de actuar

Trabaja con el estado real de reglas. Para cada familia de objetos o acciones, muestra la secuencia completa junto a un elemento similar que sea decorado.

| Estado | Qué tiene que comunicar la imagen |
| --- | --- |
| Visible antes de ser usable | Una silueta, material o rasgo compartido invita a investigar. Ilumina localmente el candidato al aproximarse o apuntar, con borde, forma o contraste además del color. Funciona sin pasar el ratón y con movimiento reducido. |
| En alcance y habilitado | Acentúa un único blanco estable. Ancla el verbo y la entrada vigente a ese blanco. Si el control vive en otro extremo del HUD, conserva el vínculo visual. |
| Bloqueado, obstruido o agotado | Retira la invitación activa. Expresa el estado real, y solo el requisito conocido cuando ayude. Al agotar, deja un cambio local reconocible. |
| Sin candidato | No sugieras que pulsar actuará sobre algo invisible. Retira las pistas caducadas. Si se repite el intento, guía la atención hacia una oportunidad real. |

El destino de la misión, el foco local y el peligro usan formas distinguibles. Ante un choque, conserva la amenaza y la acción actual, desplaza o difiere el resto. Prueba dos blancos contiguos, cámara en movimiento, oclusión, reentrada, estados nocturnos, mando y puntero si existen. Confirma que se activa lo resaltado.

Comprueba también el primer cuadro **durante** la maniobra. En Estación las flechas longitudinales del suelo se interpretaron como vía de escape. Se marcaron las dos salidas laterales y el HUD señaló la que ejecutaría la esquiva. Al desplazarse a la derecha, la pista se recalculaba y pedía volver a la izquierda durante tres pasos de 60 Hz. Las capturas anterior y posterior parecían correctas. Retirar la sugerencia mientras se ejecuta la esquiva eliminó la indicación contraria en la misma postura.

En Vuelo aparecía el sello de entrega con la saca todavía en el aire. Al aceptar la pulsación se retiró la invitación y se reservó el sello para el final del vuelo de la saca. Las capturas a 0 y 0,71 s confirmaron los dos momentos para una trayectoria de 0,70 s.

Combina una amenaza con un objeto al alcance. En Valle, con dos jabalíes y una planta a los pies, el icono de herramienta tapaba «¡Carga!» y la marca del ataque se superponía a «Recoger hierbas». Las capturas de preparación y carga mostraron el aviso despejado al ocultar temporalmente la sugerencia de recolección.

## Revelado y confirmación

- Separa el reloj de lectura del mundo detenido. Calcula el avance por tiempo de interfaz y no por fotograma. Al abrir un cuadro, consume la entrada de apertura. Mientras se revela, completar solo muestra todo el fragmento. Al terminar espera una **nueva** activación para avanzar. Separa el foco de las opciones de su activación. Evita que una pulsación mantenida, una liberación, un atajo o un doble clic acepten una consecuencia. Prueba también cuando el texto termina justo al pulsar.
- Si «Leer todo» ocupa la posición de una opción futura, un segundo clic puede decidir por el jugador. En Vuelo se separaron las zonas, se deshabilitaron las opciones durante la lectura y se dejó el foco sin selección al completarla. Al repetir el clic en (524, 581) a 1280 × 720, la segunda pulsación no encontró control. Se comprobó también que «Nueva partida» y la confirmación de borrado quedaran separadas.
- Compón la página final de antemano. Descubre grupos de [grafemas](https://www.unicode.org/reports/tr29/) o palabras sin mover lo visible. Resuelve variables y estilos antes de segmentar. Evita cortar UTF-8, signos combinados, ligaduras, emojis o texto bidireccional. Guarda solo la página activa y reutiliza la composición. Evita una entrada de caché persistente por prefijo. Comprueba página larga, cambio de escala y cierre a mitad.
- Ensayo aislado con Rive CLI 1.16.0 y Luau. En «Aéé fi fin», con la segunda e acentuada mediante U+0301, hubo 11 puntos de código, 10 grafemas y 8 glifos en la fuente probada. `utf8.graphemes` devolvió `nil`. Precalcula límites por idioma cuando sea posible y conviértelos a la unidad de la API. Con `Text:append`, conservar la cola « fin» con las mismas métricas sin `paint` y dibujar sin pintura global conservó el ancho de 164,3086 unidades y ocultó la cola. Verifica el resultado con la tipografía final y oculta también decoraciones pendientes. Consulta `rive docs luau/api/text`.
- Para revelar texto con trazados, en Estación se compuso una vez la página y se guardaron `g.textIndex`, `g.font:glyphPath(g.id)` y `g.transform` por glifo. Cada fila incorporaba a su `Path` solo los glifos nuevos hasta el índice alcanzado por tiempo. Con IBM Plex Sans Medium y español normalizado, la «í» de «aquí» apareció entera y el texto anterior conservó su posición. Ajusta los índices por los saltos de línea y respeta los límites de grafema si contienen varios puntos de código.

## Teclado y componentes

- En Puerto, Rive CLI 1.16.0 para Windows respondió `ok key` a `key 4`, pero entregó `e.key == 4` y no seleccionó el cuarto muelle. En `--commands` usa `key 52` o `key key4` para esa tecla y `key kp4` para el teclado numérico. Los dígitos 1 a 4 de la fila superior corresponden a 49–52. Confirma los códigos con `rive schema KeyboardInput` y el efecto con una captura.
- Comprobado en Windows con Rive CLI 1.16.0 y Luau: un teclado que funciona en el visor puede fallar al incrustar el juego. Coloca `FocusData` en el nodo receptor y `FocusActionTarget` en el estado de entrada; el destino es el ID del nodo, no el de `FocusData`. Reproduce una pulsación sostenida con `key up:down`, `advance 12` y `key up:up`.
- Para dibujar componentes en un layout, conecta `ScriptInputArtboard` con una propiedad `Input<Artboard<nil>>`, crea una instancia en `init` y llama a `:advance(0)` incluso para una figura estática. Si el tipo puede ser nil, compruébalo; para entradas obligatorias inicializadas por Rive, usa `late()`. Los componentes superiores en RML quedan delante.

## Layout y puntero

- Al mantener la relación de aspecto, calcula escala y márgenes en `resize` y aplica la transformación inversa al puntero antes de comprobar botones. Prueba otra proporción de ventana.
- En Órbita, la vista previa de Windows volvió a entregar la posición del botón tras despegar. Se perdía el primer aro aunque `pointer click` pasaba. Registra la posición al pulsar e ignora movimientos repetidos o de pocos píxeles antes de ceder el mando al puntero. Reproduce clic, movimiento de un píxel y varios segundos de avance. Comprueba también el arranque manual.
- En Faro, dos clics en «Reparar el faro» elegían un final y dos pulsaciones de 2 desde pausa reiniciaban la partida pese a la selección predeterminada segura. Al cambiar de panel, se ignoró durante 0,4 s solo la confirmación irreversible que repetía la misma tecla o un clic a 16 px o menos del primero. El temporizador siguió avanzando en pausa. Las capturas de ambos paneles quedaron idénticas tras la repetición inmediata y el gesto funcionó al esperar más de 0,4 s.
- Comprueba el área que ocupa el vehículo al combinar maniobras. En Vuelo sobraba sitio bajo el fuselaje en vuelo nivelado, pero al descender con alabeo la ayuda tapaba la punta del ala. Moverla a la franja superior entre ficha y menú despejó el ala. Deja los avisos de velocidad junto al instrumento si ahí siguen visibles.
- Reinicia el filtro de doble clic al redimensionar o al cambiar al teclado. En Vuelo, abrir el menú a 1024 × 768, volver con Tab, pasar a 1536 × 720 y pulsar enseguida el mismo botón solo lo iluminaba. El filtro conservaba la posición anterior durante 0,32 s. Tras reiniciarlo, el menú volvió a abrirse en ambos tamaños y se ignoró el clic fuera del lienzo.
- En Arrecife, revisa las capturas de los estados finales para detectar texto tapado por efectos decorativos. La verificación del proyecto no detecta esos solapamientos visuales.
- Si el mundo y el HUD tienen indicadores contiguos, comprueba su superposición en cada variante de equipo. En Estación, un pictograma del HUD tapaba el dígito derecho del contador físico en tres armas. Reservar una franja para el pictograma y separar el arma 20 px a 1280 × 720 dejó ambos indicadores legibles en las tres capturas.
- Al probar la vida con seis y quince corazones en Faro, la medalla de nivel tapaba el primero y, con quince, se pisaban aunque la barra cupiera. Reserva el radio exterior de la medalla y calcula el ancho de cada símbolo con su borde. Con un borde radial de 1,3 px, `min(11.3, paso*.45-1)` como semiancho interior dejó separados los corazones en ambas capturas.
- Si falta un icono pese a pasar `--verify`, compara dos versiones del mismo `Path` cerrado invirtiendo sus vértices. En la prueba del rayo de Puerto en Windows 1.16.0, con los mismos siete puntos, relleno y escala, solo se vio el contorno horario con el eje Y hacia abajo. Verifica el resultado en una captura.

Si la figura responde a clics, prueba los extremos de los botones que se superponen a ella. En Valle, el extremo derecho de «Deshacer» giraba al personaje. Comprobar primero el rectángulo dibujado del botón restauró el rostro y el torso sin diferencias de píxeles. Cuando las zonas se reconstruyen al dibujar, comprueba que se haya pintado el menú antes del siguiente clic. En este banco `advance 2` no bastó y una captura intermedia sí.

## Valle · atlas 2D y contraste de imágenes

- En Rive CLI 1.16.0, `--verify` terminó sin errores y avisó que descartaría dos imágenes solicitadas solo por nombre desde Luau. Se marcó cada `ImageAsset` con `exportFlags="1"`. Con `drawImageMeshInstanced`, un mismo cuadrado unitario sirvió para posiciones y UV. En `MeshInstances:set` se normalizaron el origen y tamaño de cada recorte por las dimensiones reales del atlas. La prueba de solapamiento, transparencia y reflejo horizontal pasó incluso con un [problema de memoria al reutilizar instancias](../../rive-runtime/references/runtime-notes.md).
- Revisa también el avance parcial de un recorte. El tejado del pozo ocultaba el agua a mitad de camino aunque el canal lleno se entendía. Se desvió el trazo junto al borde del pozo y se comprobó la secuencia en ambos sentidos. Para descubrir de derecha a izquierda, al recortar por la izquierda desplaza por igual el origen de textura y el destino en píxeles lógicos.
- Al comparar dos apariencias en un mundo animado, localiza los píxeles que difieren en el atlas y confirma sus colores en ambas capturas con la misma pose y escala. De 1667 píxeles distintos en el recuadro, solo cinco píxeles lógicos correspondían a las cejas. Se comprobó la correspondencia en 24 pares, incluidos los accesorios vistos de espaldas.
- En la marcha de perfil, invertir a la vez la separación y el pie elevado produjo dos siluetas idénticas. Alternar zancada y cruce cercano las distinguió en los cuatro calzados. Tras reempaquetar, compara cada recorte por índice sobre una rejilla común alineada por el pie. Solo cambiaron las diez poses previstas de 1132.

## Caché de texto dinámico

- Si guardas trazados por línea completa, prueba miles de valores distintos y cuenta las entradas. En Rive 1.16.0, con `Text`, `Font:glyphPath` y `Path` reales sin dibujar, Arrecife y Órbita conservaron las 1024 líneas sintéticas. Usa una cola circular y elimina la clave antigua de la tabla al sustituirla. Tras 8192 valores, Arrecife mantuvo 128 entradas y Órbita 256. En Órbita se probaron puntuaciones superiores al rango de juego. Puerto ya tenía un límite de 256.


## Valle · selección de objetos superpuestos

- Prueba el punto visible con ratón y el límite de alcance con teclado cuando un personaje se cruza con una construcción. En Valle, tocar las coordenadas internas de Pipa recogía el huevo, pero el clic redondeado a (800, 499) editaba el estanque. Se priorizó el cuerpo del animal y la entrega pendiente dentro del alcance, manteniendo la obra accesible por catálogo. En la repetición, el mismo clic y la tecla E a 23,58 píxeles recogieron un solo huevo sin alterar el estanque.

## Valle · cabeza modular en movimiento

- Si el personaje parece duplicado, compara fotogramas consecutivos del visor con el mismo atuendo y en el mismo sitio. En Valle, de perfil con rizos, la distancia entre la flor y el borde de la nuca saltaba de 13 a 20 píxeles en la captura aunque se dibujaba un solo avatar. La cara quedaba fija. Al dar la misma posición y fase a nuca, cara, pelo, accesorios y hombros, la cabeza subió y bajó con la zancada y desapareció el salto lateral. La sombra y el pie de apoyo conservan el suelo. Comprueba frente, espalda, ambos perfiles, giros y vuelta al reposo.
- Repite el trayecto junto a un objeto interactivo. En el huerto de Valle un rótulo cruzaba la cara durante la marcha. Reserva el contorno desde los pies proyectados, incluso cuando la cámara se detiene en un borde. Recoloca juntos el rótulo y el área de clic. Prueba una segunda acción simultánea arriba y abajo de la pantalla.
