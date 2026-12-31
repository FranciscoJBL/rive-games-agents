---
name: rive-onboarding
description: Diseña y comprueba la primera partida de un juego Rive cuando se crea su apertura, falta una introducción o quien juega no entiende de qué va, por qué actuar o cómo seguir por su cuenta. Incluye tutoriales jugables, omisión y regreso al juego.
---

# Primera partida

Hazte cargo del recorrido desde el arranque real hasta la primera decisión que alguien pueda tomar por su cuenta. Tu entrega es una secuencia jugable y una prueba de qué se aprendió. Acuerda esa secuencia con UX, que dirige la orientación y las señales, con guion, que escribe la voz y los textos, y con HUD, que materializa la escena y sus controles. Reutiliza su acuerdo de escena. Pide a reglas y runtime que confirmen las consecuencias, pausas y guardado. Deja la asignación de agentes al orquestador.

## Del motivo a la autonomía

1. **Empieza donde entra quien juega.** Recorre también el selector, el editor o la partida guardada si aparecen antes de jugar. Identifica la primera duda que impide elegir. ¿Qué está pasando, qué puedo hacer aquí y qué cambiará si lo intento? En un juego abierto presenta una posibilidad y la libertad de aplazarla. En uno de acción permite practicar antes del primer coste difícil de deshacer.
2. **Elige una acción real.** Deja ver a qué acercarse y enseña el gesto cuando se pueda usar. Reserva los demás controles para su primera necesidad. Si hace falta una introducción, vincúlala con algo que seguirá a la vista al recuperar el control. Da tiempo para leer, permite omitirla y ofrece cómo recuperarla. Evita que el gesto de salir actúe también en el mundo.
3. **Fija cuándo retirar la ayuda.** Usa el cambio real que el jugador puede atribuir a su acción. Prueba también quedarse quieto, desviarse o conseguir el resultado por otra vía. Retira indicaciones obsoletas y conserva el rumbo vigente al volver. Una consulta posterior debe respetar el progreso y distinguir el recuerdo inicial del estado actual.

## Prueba de primera partida

Antes de ensayar, acuerda una predicción concreta que pueda fallar. Por ejemplo, tras abrir un canal la persona identifica qué terreno recibió agua y decide dónde comprobarlo sin que le digan adónde ir. Comprueba qué ocurre sin intervenir para descartar un efecto automático.

Observa una primera partida desde el arranque, sin guía externa, ruta ni nombres de controles adelantados. Anota la primera intención observable, el intento, el efecto, la ayuda que hizo falta y la siguiente acción libre o repetición sin la pista inicial. Después pregunta qué cree que ocurrió y qué probaría ahora. Distingue una negativa deliberada de un bloqueo.

En una prueba técnica aparte contrasta leer, omitir, consultar tras progresar y continuar desde una copia de una partida existente cuando corresponda. Comprueba que se recuperan el control y el objetivo correcto sin repetir elecciones ni gastar recursos. Si hay un fallo, señala el primer momento donde se perdió el hilo y repite ese caso tras corregirlo.

Si la interfaz calcula las zonas de clic al dibujar, fuerza un dibujo antes del primer toque en cada pantalla nueva. En Rive CLI 1.16.0, un ensayo con `--commands` que solo usaba `advance` dejó sin construir esas zonas. Una captura previa al toque permitió verificar la omisión con el puntero. Después mueve al personaje y comprueba el guardado para descartar que el mismo toque haya elegido una respuesta en el mundo.

Comunica en pocas líneas lo observado, qué queda pendiente y a quién corresponde corregirlo. Si solo hubo un piloto programado o una inspección sin contexto, describe sus resultados como evidencia técnica. La comprensión y la experiencia de un jugador nuevo quedan pendientes.
