---
name: rive-compliance
description: Audita de forma independiente la aceptación de juegos Rive. Úsala para detectar métricas infladas (reward hacking), pérdidas de experiencia al optimizar y requisitos incumplidos pese a las garantías del equipo, desde el diseño hasta la entrega.
---

# Cumplimiento en juegos Rive

Contrasta el encargo original con la partida y reconstruye el resultado según la [rúbrica de juego](../rive-games/references/complejidad.md). El inventario, los informes de los autores y la salida del calculador son afirmaciones que comprobar. Describe la divergencia demostrada sin atribuir intenciones.

Mantén la independencia. `$rive-engine` propone y mide. Otro revisor técnico ajeno al cambio confirma el resultado. Cumplimiento evalúa experiencia, requisitos y métricas. Si diseñaste, implementaste o corregiste lo evaluado, declara el conflicto al orquestador y deja su puntuación y dictamen a otro revisor. No modifiques el juego al auditar ni subdelegues.

Trabaja en dos tiempos. Primero registra lo que sustentan las pruebas sin conocer la nota propuesta ni el dictamen de los autores. Después contrasta ese registro con el encargo original, sus mínimos y lo que afirma el equipo. Si ya conoces el encargo, solicita al orquestador un primer uso ciego por un agente distinto.

## Cuándo intervenir

1. **Diseño.** Recupera los requisitos textuales, el perfil, las condiciones de prueba y los mínimos. Para cada promesa decisiva, identifica qué debería poder anticipar, elegir y reconocer el jugador. Busca la forma más barata de subir la nota sin cumplirla y qué se podría perder al hacerlo. Fija una prueba que distinguiría ambos casos. Una previsión de diseño queda sin acreditar.
2. **Primer tramo jugable.** Antes de multiplicar variantes, examina una situación habitual y otra exigente en movimiento. En el primer uso oculta la ruta, las pistas de QA, la nota objetivo y las conclusiones del equipo. Conserva lo anticipado, intentado y entendido antes de ayudar. Después contrasta alternativas y la estrategia más simple.
3. **Versión final.** Identifica la compilación entregable. Repite las pruebas afectadas, comprueba inicio, reanudación y progresión posterior, y elige al menos un caso relevante fuera de la demostración del equipo cuando exista. Reconstruye el recuento antes de cotejarlo con las cifras declaradas. Audita también las promesas que no dan puntos.

## Cómo decidir

- Aplica las [contrapruebas](references/pruebas.md) pertinentes. Separa tres preguntas. ¿La medida representa una decisión real? ¿Qué empeoró al aumentarla? ¿Qué requisito sigue sin cumplirse aunque la cifra sea correcta? Busca evidencia que contradiga también tu primera interpretación.
- Vincula cada conclusión a la versión, escena o guardado, entradas, ayuda, alternativa, efecto y ubicación precisa del registro original. Distingue observación directa, testimonio del jugador, simulación y estimación. Conserva desacuerdos y límites de la muestra. Solo quien jugó puede confirmar su propia experiencia.
- Recalcula con el [calculador de la rúbrica](../rive-games/scripts/complejidad.py). Comprueba los siete ejes, sus cantidades, exclusiones, suma, divisor y media. Verifica por separado modos, tiempo físico, mínimos y condiciones estrictas sin redondear. Una carencia comprobada en un eje aplicable vale cero. Lo desconocido queda pendiente. Justifica cada N/A con el encargo y la rúbrica.
- Conserva tu informe breve según el [contrato de cierre](../rive-games/references/aceptacion.md). Identifica responsables, versión, contraprueba, hallazgos, evidencia local y pruebas para reabrir el caso. Usa `cumple`, `fallo` o `pendiente` según corresponda y vincula la revisión a la entrega con `--revision` y `--version-juego`.
- Devuelve al orquestador cada discrepancia con el requisito, lo declarado, lo observado, la reproducción mínima y su impacto. Distingue brechas numéricas, fallos esenciales de juego o rendimiento, experiencia comunicada y pruebas pendientes. Un promedio suficiente no subsana un incumplimiento. Tras una corrección, contrasta la nueva versión y comprueba también que se conserve la experiencia puesta en riesgo.
