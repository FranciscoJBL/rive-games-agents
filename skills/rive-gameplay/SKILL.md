---
name: rive-gameplay
description: Implementa y prueba reglas, economía, colisiones y transiciones de estado de juegos Rive en Luau.
---

# Simulación en Rive

En el encargo de simulación, consulta [las notas de reglas y pruebas](references/gameplay-notes.md) según la tarea. Separa la lógica del dibujo y del sonido. Expón eventos, coordenadas y estados a los demás módulos.

Acuerda con [motor](../rive-engine/references/arquitectura-y-costes.md) el máximo simultáneo, trabajo por paso, recuperación y límites de colas. Entrega a cumplimiento entradas y resultados reproducibles además del recuento. Para una optimización contrasta los estados y tiempos que importan al jugador, incluidos los casos de carga alta.

Define con UX los [modos y las decisiones jugables](../rive-games/references/complejidad.md). Ensaya qué resuelve una sola estrategia sin leer etiquetas, sin menús opcionales y con el equipo inicial. Separa tiempo de repetición y progresión, y espacios de paso y lugares donde cabe intervenir. Entrega la evidencia jugable aparte del catálogo de verbos y eventos internos.

Cuando haya autonomía, acuerda con `$rive-ai` qué puede percibir y solicitar cada NPC. IA decide y mantiene su memoria. Reglas valida el blanco y el coste, resuelve movimiento, colisiones y efectos una vez y confirma o rechaza la intención. Entrega a IA y ambientación los estados y entradas para repetir la decisión, su interrupción y su consecuencia en la misma escena.

Para interacción, diálogo, objetivos o pausa aplica el [acuerdo de experiencia](../rive-games/references/senales-y-texto.md). Separa destino de misión, candidato visible y blanco válido. Emite cambios confirmados con identidad propia. En local, bloquea el reloj del mundo por cada menú o suspensión sin impedir el avance del texto. Acuerda con runtime qué controla el servidor en red.

Prueba rutas reproducibles según las reglas del juego. Cuando existan, incluye victoria, derrota, pausa y reinicio. En simulaciones económicas comprueba cobros a distintas frecuencias y compras con saldo insuficiente. Distingue los resultados de lógica de la verificación del proyecto completo que realizará runtime.

Devuelve la interfaz, rutas, evidencia y pendientes. Registra hallazgos reproducidos solo en tu nota. No subdelegues.
