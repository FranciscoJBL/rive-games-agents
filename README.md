# Rive Games Agents

Doce skills para diseñar, implementar y evaluar juegos con Rive y Codex. La entrada es [`$rive-games`](skills/rive-games/SKILL.md). El orquestador divide el encargo, integra las decisiones y pide a alguien ajeno al cambio que contraste el resultado.

El paquete incluye el flujo de trabajo, las referencias prácticas, una métrica de complejidad y sus pruebas. Los nombres de los casos ilustrativos son alias. Los proyectos de ejemplo, partidas, recursos artísticos, credenciales y binarios de Rive quedan fuera del repositorio.

## Probarlo

Necesitas Python 3.10 o posterior para instalar y validar el paquete. Los scripts usan solo la biblioteca estándar. Para trabajar en el motor instala [Rive CLI](https://rive.app/cli) y comprueba que el comando `rive` esté disponible. Las notas técnicas identifican las versiones probadas. Consulta `rive docs` y `rive schema` para la versión que utilices.

Desde la raíz del repositorio, con `python`, `py -3` o `python3` según tu sistema, ejecuta lo siguiente.

```sh
python scripts/validate.py
python scripts/install.py --dry-run
python scripts/install.py
```

El instalador prepara las doce carpetas hermanas en `~/.agents/skills`. Para limitar la instalación a un proyecto, añade `--dest "ruta/al/proyecto/.agents/skills"` a las dos órdenes de instalación. Elige un solo destino que tu cliente descubra. Si tu entorno ya usa otra carpeta de skills, indica esa carpeta con `--dest`.

El instalador rechaza enlaces y conflictos antes de copiar. Si ya existe alguna de las doce carpetas de destino, detiene la instalación. Antes de actualizar, compara los cambios y guarda tus personalizaciones por separado. Un fallo de escritura puede dejar una copia parcial. El instalador no borra los archivos existentes ni modifica la configuración de los modelos.

Abre una sesión nueva de Codex y menciona `$rive-games`. Una petición de ejemplo sería la siguiente.

> Usa $rive-games. Diseña una aventura de exploración de complejidad general mínima 6 con personalización mínima 8. Primero quiero probar la decisión inicial. Conserva una ruta que permita ignorarla.

Si prefieres activar la coordinación automáticamente dentro de un proyecto, puedes añadir a su `AGENTS.md` la instrucción «Para crear, modificar o probar juegos con Rive, usa $rive-games». Los modelos, los permisos y la posibilidad de ejecutar subagentes dependen del entorno. Cuando falta una revisión independiente, se registra como pendiente.

## Quién se encarga de qué

| Skill | Responsabilidad |
| --- | --- |
| [rive-games](skills/rive-games/SKILL.md) | Fija objetivos, reparte el trabajo, integra cambios y presenta la evidencia. |
| [rive-copy](skills/rive-copy/SKILL.md) | Guion, voces, diálogos progresivos y consecuencias de las decisiones. |
| [rive-atmosphere](skills/rive-atmosphere/SKILL.md) | Ritmo, sonido, puesta en escena y experiencia emocional. |
| [rive-ai](skills/rive-ai/SKILL.md) | Percepción, decisiones y recuperación de personajes autónomos. |
| [rive-onboarding](skills/rive-onboarding/SKILL.md) | Primera partida, motivo para actuar, práctica, ayuda recuperable y prueba sin pistas. |
| [rive-ux](skills/rive-ux/SKILL.md) | Orientación, fricción y señales durante todo el recorrido. |
| [rive-ui](skills/rive-ui/SKILL.md) | HUD, controles, foco y legibilidad en movimiento. |
| [rive-gameplay](skills/rive-gameplay/SKILL.md) | Reglas, simulación, progresión y casos de prueba. |
| [rive-3d](skills/rive-3d/SKILL.md) | Cámara, geometría, profundidad, iluminación y GPU. |
| [rive-runtime](skills/rive-runtime/SKILL.md) | Integración RML, audio, ventana, guardado y distribución. |
| [rive-engine](skills/rive-engine/SKILL.md) | Presupuestos de rendimiento, optimización, memoria y cierre seguro. |
| [rive-compliance](skills/rive-compliance/SKILL.md) | Comprueba los requisitos y detecta atajos que inflan métricas o empeoran el juego. |

Los roles se convocan según la tarea. En una apertura, guion, primera partida, UX y HUD acuerdan qué debería poder anticipar alguien antes de pulsar. En la revisión se compara esa predicción con lo que intentó y con el cambio que pudo reconocer. Cada agente abre únicamente las referencias que necesita.

## Evaluar una versión

La [rúbrica v4](skills/rive-games/references/complejidad.md) usa una escala logarítmica sin techo. La media considera acciones, duración con progresión, gráficos, mundo, personalización, historia e IA según su aplicabilidad. Los modos se informan aparte. Se comprueba cada mínimo por separado y sin redondear. Un solo modo es válido si el encargo no pide más.

Para calcular qué magnitud hace falta para un objetivo, ejecuta desde la raíz del repositorio lo siguiente.

```sh
python skills/rive-games/scripts/complejidad.py v4 --objetivo graficos 9
python skills/rive-games/scripts/complejidad.py v4 --help
```

El [contrato de aceptación](skills/rive-games/references/aceptacion.md) explica cómo fijar la versión, contrastar las medidas y registrar los dictámenes de cumplimiento, motor y revisión técnica. La herramienta verifica la coherencia de los datos aportados. Los recorridos automáticos no demuestran por sí mismos qué descubrió una persona.

La [guía de memoria y cierre](skills/rive-engine/references/memoria-y-cierre.md) cubre límites de recursos, mediciones de una sesión larga, presión externa, persistencia y comprobación de procesos propios. Es una guía de ingeniería. Instalar las skills no instala un vigilante del sistema.

El verificador deja pendiente una sesión demasiado corta o sin tramos comparables. Un cierre ordinario forzado, procesos residuales o un presupuesto excedido bloquean la aceptación. La duración y los presupuestos se fijan para cada juego antes de medir. Si nadie observó la primera partida de un jugador nuevo, cumplimiento debe dejar ese dictamen pendiente. Estas comprobaciones mantienen intacta la escala de complejidad.

## Mantener las skills

Cuando un fallo sea reproducible, registra en la especialidad correspondiente las condiciones, el síntoma, la causa comprobada, la medida tomada y la prueba que podría revelar una regresión. Distingue hipótesis de hallazgos. Excluye conversaciones privadas, partidas, datos de terceros y rutas personales. Antes de compartir cambios, ejecuta las comprobaciones locales.

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

La validación comprueba la estructura, las cabeceras, las rutas y los enlaces internos de las skills. Las pruebas cubren instalación y evaluación. Los casos recogidos en las notas requieren su propio entorno de Rive para reproducirse.
