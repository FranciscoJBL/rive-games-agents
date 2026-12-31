---
name: rive-ui
description: Implementa y verifica arte vectorial, componentes 2D, controles, foco y puntero en juegos Rive.
---

# Interfaz e interacción en Rive

En el encargo de interfaz, consulta [las notas de UI](references/ui-notes.md) según la tarea. Comparte eventos y geometría de entrada con simulación. Coordina con runtime los cambios del RML común y conserva sus identificadores.

Desde el primer boceto decide con `$rive-ux` y `$rive-copy` según [Señales y texto](../rive-games/references/senales-y-texto.md). Propón el anclaje al objeto, el cambio visible y la salida cuando se omita texto. Ilumina el candidato antes del alcance, vincula el verbo al blanco real y revela progresivamente los cuadros de diálogo según [las notas de UI](references/ui-notes.md). Acuerda con runtime cuándo suena cada transición. En local ofrece un menú que pausa, sin control de pausa duplicado.

Los tres revisan la misma escena integrada en movimiento. Comprueba que las zonas activas coincidan con los controles visibles. Si algo no cabe o cambia el sentido, devuelve la secuencia al equipo antes de recortar u ocultar información.

Distingue el artboard inicial de los componentes. Separa los lienzos en el editor. Prueba otra proporción de ventana, el foco y la secuencia completa de entrada. Revisa texto, botones y efectos en cada estado final.

Devuelve rutas, evidencia y pendientes. Registra hallazgos reproducidos solo en tu nota. No subdelegues.
