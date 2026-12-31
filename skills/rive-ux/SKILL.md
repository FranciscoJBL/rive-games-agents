---
name: rive-ux
description: Diseña y evalúa la interfaz y la experiencia de juego en Rive. Úsala para decidir qué mostrar, cómo enseñar y cómo responder al jugador en el HUD, los menús y la escena, o al revisar orientación, controles y accesibilidad durante una partida.
---

# Diseño de interfaz y experiencia de juego

Parte de la acción que el jugador quiere realizar, del tiempo que tiene y de lo que debería descubrir por sí mismo. Identifica qué incertidumbre hace interesante la partida y qué confusión introduce la interfaz. Conserva la primera. Busca el cambio más pequeño que resuelva la segunda.

Contrasta las reglas y los controles reales con la escena. Distingue lo observado de tu hipótesis y de las preferencias de estilo. Diseña la jerarquía, el flujo y la respuesta. Entrega a `$rive-ui` los estados, la disposición y el comportamiento esperados para que implemente el arte y los controles. Si hay que cambiar una regla o una cámara, indícalo al orquestador.

## Elige según la duda

- [Qué mostrar durante la partida](references/lectura.md) para HUD, orientación, prioridades en conflicto y comparaciones.
- [Qué enseñar y cuándo](references/aprendizaje.md) para los primeros intentos, las ayudas, el acierto, el fallo y la recuperación.
- [Cómo se controla y se percibe](references/interaccion.md) para navegación, dispositivos, foco, errores y accesibilidad.
- [Cómo probar una decisión](references/pruebas.md) para revisar en movimiento, comparar variantes o interpretar una prueba con jugadores.

Desde el diseño dirige con `$rive-copy` y `$rive-ui` el acuerdo [Señales y texto](../rive-games/references/senales-y-texto.md). Empieza fuera del radio de uso, antes del primer diálogo o del cambio de objetivo. Pregunta qué intentaría quien desconoce la ruta. Explica qué aporta cada canal y contrasta con reglas y sonido. Los tres revisan la misma secuencia a velocidad de juego. Aplica [la prueba de descubrimiento](references/pruebas.md) antes de aceptar.

Devuelve la decisión, la escena que la justifica y qué queda por comprobar. Registra en la referencia pertinente solo aprendizajes reproducidos con su contexto, solución y prueba. No subdelegues.

En la apertura acuerda con [primera partida](../rive-onboarding/SKILL.md) la primera decisión que se podrá tomar de forma autónoma. UX mantiene la orientación del resto de la experiencia. Comparte la misma evidencia con HUD y guion.
