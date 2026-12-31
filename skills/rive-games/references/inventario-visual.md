# Inventario visual de referencia · alcance

Los nombres son alias de casos de prueba. Los proyectos, imágenes y fuentes de los juegos no se distribuyen. Usa las tablas para comparar el mismo tipo de oportunidad en tu propia escena.

El inventario U registra aportes visuales diferenciados visibles al jugar. Esta tabla conserva los recuentos técnicos históricos, no sus puntuaciones. En v4 aplica las muestras y los controles de [dirección y acabado](acabado-visual.md). U por sí solo no acredita una mejora.

| Juego | Motivos de escena | Detalles | Efectos y animaciones | Interfaz | U |
| --- | ---: | ---: | ---: | ---: | ---: |
| Arrecife | 9 | 20 | 22 | 10 | **61** |
| Órbita | 8 | 16 | 17 | 16 | **57** |
| Puerto | 24 | 40 | 20 | 24 | **108** |

## Criterio común para 2D y 3D

**Para admitir un aporte, debe estar acabado y distinguirse a escala normal de juego en al menos un estado accesible.** Comprueba su silueta, patrón o movimiento en contexto. Excluye sustitutos provisionales, defectos accidentales, rasgos que solo se aprecian ampliando la imagen y cambios internos sin diferencia visual perceptible. La presencia de una forma en el código por sí sola resulta insuficiente.

1. Separa inventario técnico de inventario acreditado U. Examina también mejoras, opciones y finales para depurar el primero. Para U y sus tres muestras admite solo estados efectivamente observados en recorridos de primer uso o variantes cuyo descubrimiento se contrastó en el juego. Excluye de la experiencia evaluada la tienda no descubierta, los estados forzados y el contenido que exigió guía previa. Registra la muestra, la ayuda y los límites. Un catálogo técnico no sustituye esa evidencia. Conserva una captura o secuencia y el recurso o código de cada grupo.
2. Cuenta una vez el diseño base de cada sujeto, objeto o elemento del paisaje. Suma un detalle si se puede señalar y suprimir conservando la base y perdiendo un rasgo reconocible. Por ejemplo, el pez aporta su silueta, la aleta lateral aporta su forma y el aleteo aporta un movimiento independiente.
3. Cuenta una vez cada efecto o secuencia visual con comportamiento propio. Agrupa las fases de un mismo gesto, los fotogramas y las partículas de un sistema. Distingue movimientos con trayectorias o respuestas independientes, como el alabeo y el cabeceo. En la interfaz cuenta cada motivo, control o respuesta gráfica particular. Agrupa los valores y textos que solo cambian el contenido del mismo diseño.
4. Asigna cada aporte a una sola columna y deduplica en todo el juego. Una pareja simétrica, un patrón repetido, los cuatro muelles iguales, los cambios de escala, los recolores y las variaciones triviales de una semilla suman una sola vez por diseño. El cambio del aro al cruzarlo cuenta como una respuesta, con independencia de cuántos colores de resultado haya.
5. Para cantidades grandes conserva un catálogo reproducible de diseños y rasgos con sus estados, identificadores de reutilización y reglas de deduplicación. Verifica la visibilidad en el juego y revisa las variantes dudosas. Un millón de detalles realmente diferenciados y acreditados añade un millón a `U`. El número de combinaciones posibles, píxeles, polígonos, capas técnicas o llamadas de dibujo carece de valor por sí solo.

Para comparar versiones conserva el inventario anterior, documenta las altas, bajas y fusiones y repite el examen de profundidad y calidad a escala de juego. Si faltan pruebas de un grupo, identifícalo como pendiente.

## Arrecife · 61

Revisa la portada, un giro, la recogida, el daño, la pausa y la victoria. Contrasta las siluetas, las señales del entorno, el marcador y el cambio de estado al recoger una perla.

**Lectura y acabado.** La perla tiene un borde blanco y un halo que la separan del agua. El erizo destaca por las púas y el ceño, incluso junto a los corales. En el pez de portada se distinguen la lengua rosada y el brillo del ojo. Tras un golpe, el escudo rodea al pez y un corazón pierde el relleno.

| Grupo | U | Aportes diferenciados |
| --- | ---: | --- |
| Motivos de escena | 9 | Pez protagonista · erizo · perla · cardumen · colina submarina · rocas · algas · coral · agua |
| Detalles del pez | 12 | Ojo · brillo ocular · mejilla · boca abierta · lengua · pecas · reflejo del lomo · vientre · aleta lateral · aleta dorsal · aleta ventral · cola |
| Detalles del erizo | 6 | Púas · ceño · ojos · boca recta · brillo · peca |
| Detalles de la perla | 2 | Nácar irisado · reflejos puntuales |
| Efectos del entorno | 8 | Luz superior · haces de luz · olas de superficie · partículas suspendidas · burbujas ascendentes · paralaje · nado del banco · vaivén de las algas |
| Animación de personajes | 7 | Aleteo · coletazo · parpadeo · inclinación al girar · estela de burbujas · flotación de portada · balanceo del erizo |
| Efectos de juego | 7 | Halo de la perla · centelleo · estallido al recoger · escudo · intermitencia del pez herido · destello rojo al recibir daño · estrellas de victoria |
| Interfaz | 10 | Título en relieve · botón · triángulo de jugar · ratón · tecla de flecha · corazón · cápsula de contador · pausa · velo de pausa · realce al pasar el puntero |

## Órbita · 57

Compara un giro, una subida, un acierto, un fallo, la pausa y el silencio. Busca correspondencia entre lo que la cámara muestra al cruzar el aro, la regla de colisión y el mensaje de cabina.

**Lectura y acabado.** La cara iluminada de las mesetas, sus estratos y la pérdida de contraste a distancia separan los planos. El cerco turquesa destaca sobre el cañón rojizo. Las marcas oscuras de la mira delimitan el centro y la barra de aros deja libre la trayectoria.

| Grupo | U | Aportes diferenciados |
| --- | ---: | --- |
| Motivos de escena | 8 | Deslizador · aro · meseta · cielo · sol · estrellas · cirros · río |
| Detalles de la nave | 9 | Cabina · ala · franja del ala · deriva · luz de posición · turbina · tobera · franja dorsal · luz de cola |
| Detalles del aro y del entorno | 7 | Cerco del aro · abrazadera · luz de la abrazadera · estratos · coronamiento de la meseta · bandas solares · límite luminoso del carril |
| Efectos del entorno | 9 | Cámara de seguimiento · sombreado facetado · bruma · halo solar · deriva solar · deriva de los cirros · ondulación del río · reflejo solar · sombra de la nave |
| Animación y efectos de vuelo | 8 | Alabeo · cabeceo · chorro de propulsión · giro del aro · indicación de cruce en el aro · cambio momentáneo del campo de visión · destello de error · flotación de portada |
| Interfaz de menú y controles | 9 | Título con sombra desplazada · franjas diagonales · botón · flecha · ratón · placa de control · altavoz · marca de silencio · pausa |
| Interfaz de vuelo y respuesta | 7 | Mira · barra de aros · medidor de fallos · oscurecimiento de bordes · velo de pausa · aviso que se desvanece · realce al pasar el puntero |

## Puerto · 108

Compara las plataformas libres y de niveles 1–3, las dos rutas, los tres servicios, el ciclo de vuelo, el cobro y los diálogos. Distingue las variantes visibles de la geometría que queda oculta.

**Lectura y acabado.** El signo de suma del terreno libre da paso a una H al construir. Los depósitos y el pórtico cambian la silueta en los niveles siguientes. Un anillo amarillo enlaza el muelle seleccionado con su marcador. El panel lateral deja visibles los cuatro muelles y distingue las acciones bloqueadas con un candado o un botón atenuado.

| Grupo | U | Aportes diferenciados |
| --- | ---: | --- |
| Motivos de costa | 9 | Agua · islote · piedra · palmera · arbusto · faro · boya · remolcador · gaviota |
| Motivos del muelle | 9 | Pasarela · plataforma · contenedor · cono · baliza de pista · depósito · surtidor · pórtico · nave |
| Motivos de la central | 6 | Hangar · torre · radar · banderín · módulo de servicio · antena de comunicaciones |
| Detalles de costa | 8 | Playa · cima verde · tronco anillado · hoja plegada · bandas del faro · linterna · techo del faro · puerta del faro |
| Detalles de navegación | 5 | Mástil de la boya · baliza de la boya · cabina del barco · techo del barco · mástil del barco |
| Detalles del muelle | 10 | Barandilla · línea de borde · marcas de pasarela · defensas del muelle · bandas perimetrales · topes · signo de obra · marcas de aterrizaje · H de pista · luces de pista |
| Detalles de carga | 4 | Cinchas del contenedor · bandas del depósito · cable · gancho |
| Detalles de la central | 6 | Puerta de hangar · ventanas de hangar · franja de torre · cristalera de control · mástil de torre · paneles de servicio |
| Detalles de la nave | 7 | Cabina · alas · derivas · motores · toberas · franjas de fuselaje · luces de posición |
| Efectos de luz y agua | 7 | Iluminación facetada · oleaje · destellos del agua · espuma · sombra del muelle · sombra de la nave · estela del barco |
| Animación ambiental | 6 | Balanceo del barco · flotación de la boya · vuelo de aves · destello de baliza · giro de radar · ondeo de bandera |
| Animación y efectos de gestión | 7 | Anillo de selección pulsante · descenso · flotación de la nave · despegue · chorros · parpadeo de luces de posición · cobro flotante |
| Interfaz gráfica e iconos | 15 | Logo · moneda · avión · velocidad · altavoz · marca de silencio · pausa · continuar · estrella · rayo · cambio de ruta · candado · servicios · confirmación · suma |
| Interfaz de gestión y respuesta | 9 | Marcador de muelle · barra continua · barra segmentada · botón · panel de gestión · banda superior · banda inferior · diálogo modal · realce al pasar el puntero |

### Calibración técnica aparte

En Rive CLI 1.16.0, tres capturas GPU de Puerto mostraron la misma malla de 1 550 400 bytes y una llamada de dibujo de 48 450 vértices, con 32 bytes por vértice y una instancia. La pasada 3D principal envió **16 150 triángulos**. Para obtener este dato en otro juego, compara el número de vértices del recurso con el recuento de cada envío al dibujar. La malla del ejemplo contiene variantes que el shader deja fuera del encuadre según el estado. El total enviado incluye también geometría ocluida o degenerada, excluye la interfaz y se refiere a cada pasada ejecutada. La imagen puede reutilizarse entre refrescos. Este dato técnico queda fuera de `U`.
