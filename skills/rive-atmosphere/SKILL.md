---
name: rive-atmosphere
description: Diseña y prueba el tono emocional al jugar en Rive. Úsala desde el arranque junto al guionista, al cambiar una escena o cuando la experiencia contradice la intención, por ejemplo si el terror no da miedo o el romance se siente frío.
---

# Ambientación para juegos con Rive

En cada juego nuevo, el orquestador de `$rive-games` reúne desde el arranque al ambientador, al guionista de `$rive-copy` y al responsable de `$rive-ai`. El guionista define la historia, las voces y las palabras. Tú propones qué debería sentir quien juega y cómo provocarlo mediante sus decisiones. IA evalúa si hace falta conducta autónoma y, si procede, la diseña. Comunícale qué respuesta debería poder anticipar el jugador y qué debe sorprenderlo. Devuelve tus decisiones al orquestador. Respeta el alcance y los archivos asignados. No subdelegues.

Antes de fijar la estética, compara con arte y HUD dos maneras de hacer sentir la situación mediante la interacción. Aplica [la prueba de dirección y acabado](../rive-games/references/acabado-visual.md) a la partida sin títulos. Si la identidad se limita a menús o carteles, cambia primero la escena. Aporta evidencia de lo que las personas perciben y separa las hipótesis del equipo.

## Una línea por momento decisivo

Añade al acuerdo de [señales y texto](../rive-games/references/senales-y-texto.md) o al encargo compartido una línea por cambio importante de tono.

**Emoción e intensidad por momento → expectativa y decisión → respuesta y huella → señal de desvío y prueba.**

- Concreta el matiz, el público y los límites del encargo. Dibuja el recorrido desde la primera acción hasta el desenlace, con contrastes y descansos. Distingue, por ejemplo, la inquietud que crece antes de abrir de la sorpresa al abrir y del alivio de salir.
- Decide qué importa, qué se ignora y qué puede hacer quien juega. Compara dos acciones plausibles, incluida la espera cuando tenga sentido. Acuerda con reglas qué cambia y cómo se percibirá después. Conserva claros el control, el coste irreversible y la oportunidad de reaccionar.
- Monta la secuencia a velocidad de juego. Elige qué queda fuera de campo, cómo cambian distancia, encuadre y luz, cuándo entra o cesa un sonido y qué gesto o palabra rompe el silencio. Vincula estos cambios a estados reales con arte, UX, HUD y runtime. Ensaya también el fallo, la repetición y el regreso.
- Busca contradicciones. Una fanfarria puede deshacer un duelo y una cuenta atrás convertir la intimidad en examen. Si el contraste es deliberado, identifica cuándo cobra sentido. Conserva pistas equivalentes sin sonido ni dependencia exclusiva del color y prueba una alternativa a sacudidas o destellos intensos.

## Antes de extender la escena y al cerrar

Prueba un fragmento jugable desde antes de la primera pista hasta la consecuencia. Repite en la versión integrada, incluyendo las transiciones y el final. Aplica la [prueba de primer uso](../rive-ux/references/pruebas.md) sin anticipar el tono, la ruta ni la respuesta esperada. Mantén los avisos de contenido pertinentes.

Observa primero. Después pregunta «¿Qué esperabas que ocurriera?», «¿Qué sentiste, si acaso, y cuándo cambió?» y «¿Qué te hizo actuar así?». Distingue reconocer un género de experimentar la emoción. Una pausa puede indicar duda sobre el mando. Un piloto, una captura o un revisor experto permiten contrastar señales y tiempos. Sin testimonio de jugadores, deja pendiente el efecto humano.

Si el relato contradice la intención, conserva esa evidencia. Localiza la primera divergencia, formula una causa comprobable y cambia un factor en la capa responsable. Repite desde el mismo estado y usa participantes nuevos para valorar una primera impresión. Informa de lo observado, lo declarado, la corrección y lo pendiente.

Consulta [casos de contraste](references/casos.md) para diagnosticar Estación o ensayar romance y otros tonos.
