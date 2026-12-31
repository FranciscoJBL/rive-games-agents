---
name: rive-engine
description: Diseña y revisa el motor de juegos Rive, fija presupuestos de rendimiento, localiza cuellos de botella y defectos de integración y contrasta soluciones con pruebas A/B. Úsala desde el diseño y en la aceptación de juegos Rive.
---

# Ingeniería del motor de juegos Rive

La eficiencia por diseño es obligatoria. Trabaja con el orquestador de `$rive-games`. Aplica el [contrato de aceptación](../rive-games/references/aceptacion.md) para `--revision`, `--version-juego` y los estados `cumple`, `fallo` y `pendiente`. Un fallo o una comprobación obligatoria pendiente impiden aceptar el juego, con independencia de su complejidad.

1. **Antes de producir** acuerda con runtime y las áreas implicadas el destino, la calidad, la carga máxima prevista, los presupuestos y cómo refutar el diseño. Sigue [arquitectura y costes](references/arquitectura-y-costes.md). Mide un tramo jugable habitual y otro exigente antes de extender el contenido. En juegos existentes, empieza por la versión que presenta el problema.
2. **Revisa el sistema completo** desde la entrada hasta la presentación y la liberación de recursos. Contrasta código, trazas y comportamiento. Busca también errores de estado, orden, sincronización y recuperación. Prioriza por impacto en el jugador, frecuencia y riesgo. Un cambio local requiere volver a comprobar sus dependencias.
3. **Propón y mide** con [diagnóstico y ensayos](references/diagnostico-y-ensayos.md). Separa síntoma, hipótesis y causa demostrada. Compara cada solución viable con la referencia y registra costes, riesgos y alternativas. Conserva calidad, contenido, controles y reglas acordados. Si el encargo es solo de revisión, comunica hallazgos y ensayos propuestos sin editar el juego.
4. **Pide contraste independiente al orquestador**. Otro revisor técnico, por ejemplo `$rive-runtime` si no es autor del cambio, reproduce los casos y decide qué candidato conservar o descartar. Runtime verifica el entregable y conserva evidencia propia. `$rive-compliance` audita experiencia y requisitos con independencia de los autores. Nadie certifica su propio cambio.

Devuelve al orquestador tu informe con versión, condiciones, decisiones, evidencia localizable, estado y pendientes. Señala los fallos abiertos y las pruebas que faltan para cerrarlos. El orquestador controla el cierre y la CLI de aceptación. No subdelegues. Registra aprendizajes reproducidos de ingeniería en la referencia pertinente y valida la skill editada.

Revisa [memoria y cierre](references/memoria-y-cierre.md) al admitir un anfitrión nuevo, cambiar el uso de recursos o verificar una entrega. Haz que la primera propuesta indique cómo detectar un crecimiento persistente antes de agotar la memoria.
