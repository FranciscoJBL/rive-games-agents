# Lengua, terminología y valores que cambian

## Escribir en la variedad del juego

Respeta el idioma y el público pedidos. Busca muestras aprobadas de la misma función y voz. Una guía de instalación no fija cómo se hablan dos hermanas. Si falta una variedad explícita, conserva la ya usada en el proyecto. Para un juego nuevo en español sin más indicios, elige un tratamiento consistente y vocabulario comprensible para el público previsto. No deduzcas el dialecto de la máquina o de una palabra aislada.

Prueba un mismo interlocutor en momentos sucesivos. «Mira la aguja. Suelta la rueda» y «Mirá la aguja. Soltá la rueda» son dos soluciones posibles. «Mire la aguja. Suelte la rueda» cambia la relación. Comprueba también pronombres, posesivos, negaciones y formas de dirigirse a un grupo. Hay combinaciones regionales legítimas de tuteo y voseo. Contrasta con muestras de la comunidad y, para dudas concretas, con el [DPD sobre el voseo](https://www.rae.es/dpd/voseo).

Cuida tildes también en mayúsculas, signos de apertura, vocativos y géneros gramaticales. Si el género del personaje es desconocido, prueba «Ya puedes salir» antes de recurrir a marcas que dificulten leer el mensaje en marcha. Respeta las formas de identificación elegidas por el usuario y los personajes.

## Fijar lo que se necesita reconocer

Si hay varios nombres para una misma cosa, conserva el término que el jugador puede relacionar con la acción, el efecto y el objeto. Acuerda los pocos términos que puedan confundirse, con ejemplos de uso. En una mina, «bomba de agua» y «carga explosiva» evitan que «Usar bomba» prometa dos resultados. Dos personajes pueden decir «la vieja» y «la bomba» cuando ya se sabe de qué hablan.

Para traducir o introducir cadenas nuevas, sigue el sistema del proyecto. Distingue identificadores por significado aunque el texto coincida. «Carga» puede ser mercancía, energía o una orden. Da a quien traduce el contexto que cambia la interpretación, como el hablante, el objeto visible, el gesto, lo que sustituye cada variable y la restricción de tiempo. Ajusta los juegos de palabras al efecto que deben causar y vuelve a probar la solución si son pistas.

## Probar el texto con valores reales

- **Frase completa.** Evita construir mensajes con fragmentos cuyo orden o concordancia deban cambiar al traducir. Respeta el formato existente de marcadores y permite reordenarlos cuando sea posible. En estos ejemplos las llaves indican datos, sin prescribir una API de Rive.
- **Contadores.** Para una meta de perlas, prueba «Falta 1 perla», «Faltan 2 perlas» y la transición a «Ya están todas» o a la pantalla de victoria. Si un contador visible ya resuelve la duda, prueba dejar solo «Perlas 11/12». Para cantidades grandes o idiomas nuevos, consulta las [reglas de plurales de Unicode](https://cldr.unicode.org/index/cldr-spec/plural-rules) y sus [ejemplos en español](https://www.unicode.org/cldr/charts/48/verify/numbers/es.html). La forma gramatical también depende de la frase completa.
- **Precios y moneda.** Prueba saldo cero, uno por debajo, precio exacto y máximo. Diferencia coste total de importe faltante. «Te falta 1 crédito» y «Te faltan {n} créditos» requieren cambiar el verbo. Asegura que el redondeo o una abreviatura no prometan una compra que se rechaza.
- **Tasas y tiempo.** Pasar del 20 % al 25 % son 5 puntos porcentuales o un 25 % de aumento relativo. «20 % → 25 %» puede ser más claro si ambas cifras se refieren a la misma probabilidad. Para esperas, contrasta el contador con la disponibilidad real, la pausa y la aceleración. Evita «0 s» con el control aún bloqueado.
- **Datos y mandos.** Sustituye identificadores por nombres visibles, respeta reasignaciones y confirma «pulsa», «mantén» y «suelta» contra el evento. Si no se conoce el dispositivo, nombra la acción y acuerda con UI cómo mostrar el control aplicable. Prueba nombres largos, vacíos, acentuados y con caracteres especiales admitidos.
- **Avisos por clave en Luau.** En Estación con Rive CLI 1.16.0, exportar directamente `V.avisos = {lleno = "..."}` provocó `Cannot add indexer to table` al consultar `V.avisos[clave]` desde otro módulo con una clave de tipo `string`. Declarar antes `local avisos: {[string]: string} = {...}` y publicar `V.avisos = avisos` permitió verificar el proyecto y probar los siete identificadores desde el módulo consumidor.
- **Montaje.** Verifica en el render la cadena final con cifras anchas, las fuentes del juego, las traducciones disponibles y el espacio más estrecho previsto. Revisa saltos que separen número y unidad, signo y cantidad o verbo y negación. Si no cabe, prueba reformular o ajustar con UI antes de perder información o legibilidad. Una cadena artificialmente larga sirve para detectar cortes, no valida la traducción.

En otro idioma conserva intención, efecto, conocimiento del personaje y lectura de la señal. Revalida referencias culturales y variedades con hablantes del público cuando sea posible. La [investigación sobre adaptación entre variedades del español](https://aclanthology.org/2025.mtsummit-2.7/) ensayó transformaciones hacia México y Argentina. Una base común exige revisar también gramática, estilo y términos. Véanse los [casos de localización en juegos, apartados 7 y 8](evidencia-juegos.md).
