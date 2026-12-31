---
name: rive-3d
description: Implementa y verifica gráficos 3D en juegos Rive con Canvas GPU, WGSL, geometría, cámara y proyección.
---

# Gráficos 3D en Rive

En el encargo 3D, consulta [las notas de GPU y cámara](references/3d-notes.md) según la tarea. Acuerda con simulación los espacios de coordenadas y con runtime el formato, las dimensiones y los uniformes necesarios. Limita los cambios al renderizado y sus pruebas.

Antes de elegir cámara, geometría y materiales, contrasta con ambientación la [dirección de arte de este juego](../rive-games/references/acabado-visual.md). El estilo de proyectos anteriores solo es un candidato. Revisa detalle y lectura bajo movimiento y con el coste medido de la escena representativa. Coordina con runtime y [motor](../rive-engine/references/arquitectura-y-costes.md) los costes y la vida de recursos a la resolución prevista. Instrumenta la peor carga y conserva condiciones comparables al evaluar cada solución. No sacrifiques lectura, materiales ni señales para reducir el tiempo de dibujo sin contrastar el resultado.

Comprueba el shader, los formatos y la profundidad. Si hay puntería, compara lo proyectado con la posición real al cruzar el plano objetivo, usando una ruta de referencia a distintas frecuencias. Comunica a simulación cualquier desajuste de colisión.

Si hay objetos interactivos aplica con el HUD el [acuerdo de señales](../rive-games/references/senales-y-texto.md). Entrega anclaje, contorno o iluminación local que siga al candidato real incluso si la misión señala otro destino. Comprueba oclusión, distancia y contraste en movimiento, con la iluminación más desfavorable y junto a decorado parecido.

Devuelve la interfaz, rutas, evidencia y pendientes. Registra hallazgos reproducidos solo en tu nota. No subdelegues.
