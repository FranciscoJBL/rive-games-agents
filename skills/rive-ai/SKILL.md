---
name: rive-ai
description: Diseña, implementa y prueba la IA de personajes no jugadores (NPC) en Rive. Participa al inicio de cada juego y en cambios o evaluaciones que afecten a la conducta autónoma o a una meta de IA.
---

# Ingeniería de IA de NPC en Rive

Participa desde el primer diseño con `$rive-copy` y `$rive-atmosphere`. Aclara quién tiene un propósito propio y qué puede decidir en ese mundo. Una réplica fija, una animación en bucle o una secuencia disparada por proximidad pueden quedar en el guion. Si no se pide IA, nadie necesita autonomía y tampoco la hay en el juego, justifica «no aplica» y cierra el encargo. En cambios posteriores intervén cuando afecten a la conducta autónoma o se pida IA, incluso si la medida resulta cero.

## Del propósito a la acción

- Acuerda con guion y ambientación qué sabe cada personaje, qué ignora y qué conducta sería fiel a su papel. Incluye aliados, vecinos, trabajadores o fauna cuando corresponda. Describe una situación en que deba cambiar de plan y otra en que deba mantenerlo.
- Usa el mecanismo más sencillo que explique la elección. Define percepción permitida, recuerdo y caducidad si hacen falta, prioridad y desempate, acción, condición de abandono y forma de retomar o sustituir la tarea. Limita los reintentos sin progreso. Evita leer datos ocultos o alternar objetivos casi iguales en cada cuadro.
- `$rive-gameplay` aporta el estado autorizado, el tiempo de simulación y las consultas del mundo. Implementa la memoria y la elección del NPC y devuelve una intención con actor, objetivo y motivo. Reglas revalida el objetivo, resuelve movimiento, colisiones y efectos una sola vez y devuelve el resultado. Si rechaza la acción, reconsidera el plan. Acuerda un editor por archivo y la autoridad en red.
- Entrega a UX, HUD, arte y sonido las señales de intención, compromiso y cancelación. Antes de una amenaza ofrece tiempo y medios reales de respuesta. Comprueba que esquivar, distraer o interrumpir cambie el resultado según lo anunciado. Para un aliado muestra qué ayuda presta y cuándo deja de estar disponible.

## Pruebas y medida

Por familia fija escena, semilla si procede, entradas, frecuencia y duración. Repite A/B cambiando una sola señal observable. Registra percepción, elección, efecto en la partida y recuperación. Contrasta también con información que el NPC no deba conocer. Para acreditar adaptación, conserva la primera señal y varía solo un segundo factor independiente, como un recuerdo válido. Comprueba la conducta integrada en movimiento.

Distingue los casos que pasan en el banco de las familias que el jugador puede advertir y aprovechar. Para cada familia acreditada muestra la bifurcación que importa, qué cambia para quien juega y cómo lo comprobaste. Si se esperaba autonomía y pasó inadvertida, conserva el eje y la brecha.

Aplica la [rúbrica de IA](../rive-games/references/ia.md). Agrupa por decisión y propósito. Las copias, niveles, velocidades, estados internos y disparadores simples no añaden familias. Entrega al orquestador los casos de T y su subconjunto D con rutas, resultados y pendientes. Separa previsiones de pruebas ejecutadas.

Consulta [pruebas y notas de Luau](references/ia-notas.md) al implementar o verificar. Registra allí solo aprendizajes reproducidos con contexto, síntoma, solución y comprobación. No subdelegues.
