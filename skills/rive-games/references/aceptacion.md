# Aceptación de una entrega Rive

**Una cifra suficiente es una de las comprobaciones.** También deben cumplirse el encargo, la experiencia jugable y la eficiencia del diseño y del programa. Un requisito incumplido bloquea la aceptación. Una prueba ausente la deja pendiente. No uses la media para compensar pérdidas ni cambies la rúbrica o los presupuestos a posteriori. Conserva los estados por separado en el resumen al usuario.

## Quién decide y cuándo

| Momento | Cumplimiento | Motor y contraste técnico |
| --- | --- | --- |
| Antes de producir | Recupera el encargo literal, incluidas condiciones que no suman puntos. Identifica cómo se podría subir la nota empeorando el juego y propone una prueba que lo descubriría. | Motor traza los flujos críticos, coste con carga máxima, propiedad y liberación de recursos. Con runtime fija equipo, calidad, resolución, presupuestos y prueba de sesión sostenida. |
| Primer tramo jugable | Examina el primer uso, una situación exigente y una alternativa que omita la novedad. Devuelve cualquier inflación al área responsable antes de generar variantes. | Mide un tramo real y contrasta lo previsto con el coste observado. Corrige trabajo redundante, crecimiento sin límite y bloqueos antes de escalar. |
| Versión de entrega | Reconstruye las medidas sin aceptar la nota propuesta. Busca contrapruebas fuera de la demostración, audita el divisor y verifica cada promesa contra la experiencia. | Motor perfila la versión completa y propone soluciones con riesgos. Otro técnico reproduce la evidencia y comprueba el resultado de las optimizaciones, sus regresiones y el ciclo de vida. |

El orquestador conserva en el área de trabajo el encargo, compromisos, presupuestos originales y evidencia de cada versión. Proporciona el mismo material a ambos especialistas. Quien hace el primer uso ciego recibe solo la versión jugable, sin la ruta ni la nota esperada. Guarda su lectura antes de revelar las afirmaciones del equipo. Si cumplimiento conoce el diseño, usa para ese primer uso un revisor distinto. Cumplimiento puede cuestionar también a motor. Nunca arbitra una disputa quien implementó el cambio.

- [Cumplimiento](../../rive-compliance/SKILL.md) entrega el dictamen sobre requisitos y experiencia. Al contrastar dos variantes deja constancia de qué mejora, qué empeora y qué no se pudo observar. Un síntoma real conserva su validez aunque la causa aún sea incierta.
- [Ingeniería de motor](../../rive-engine/SKILL.md) responde por arquitectura, medición y propuestas. La eficiencia por diseño requiere límites de trabajo y recursos y una estrategia de liberación, además de buenos tiempos. Un proceso que excede la sesión o una cola sin límite pueden fallar aun con buena mediana de cuadro.
- **Contraste técnico** es una tarea puntual de verificación independiente. Reutiliza a runtime si es ajeno al cambio o asigna otro agente con la guía de [ensayos de motor](../../rive-engine/references/diagnostico-y-ensayos.md). Confirma por reproducción propia la cadencia presentada y los costes, y decide sobre las soluciones. Un miembro del equipo que propuso o implementó la optimización no puede dar este visto bueno.
- **Orquestador** resuelve discrepancias mediante la prueba mínima que discrimine las hipótesis. No convierte una objeción documentada en aprobación por mayoría. Al crear, devuelve el defecto a su responsable, repite la prueba negativa y los controles afectados, y obtiene los dictámenes para la versión corregida. Si solo se pidió auditar, informa sin modificar el juego.

## Evaluar las soluciones

Para cada cambio relevante identifica la hipótesis, las variantes A y B, el resultado objetivo y las cualidades a preservar. Repite el mismo escenario, con los mismos controles y condiciones y suficiente duración para separar el efecto de la variación natural. Conserva registros y tolerancias. En la primera partida evita enseñar la solución antes de observar el intento. Comprueba después la versión integrada.

Conserva una mejora solo si su beneficio se reproduce y respeta los requisitos. Descarta, por ejemplo, una ganancia obtenida ocultando rivales, empobreciendo el sonido o reduciendo la resolución pactada. Una adaptación dinámica puede ser válida si estaba prevista, se comunica y conserva los mínimos. Si ninguna variante sirve, deja abierto el defecto. No es obligatorio modificar una referencia que ya satisface el diseño y los presupuestos. En tal caso verifica la referencia directamente.

## Acta mínima reproducible

El calculador [complejidad.py](../scripts/complejidad.py) mantiene la aritmética v4. Un cálculo preliminar puede hacerse sin acta. Para cerrar, el orquestador usa una carpeta local de pruebas, fuera del juego y sin datos personales. Un acta por versión y configuración. Usa un ID trazable al contenido, por ejemplo una revisión inmutable acompañada de las huellas del ejecutable, recursos y ajustes. Una etiqueta reutilizable como «final» no identifica la entrega.

1. Sobre el comando v4 con las medidas reconstruidas y todos los mínimos, añade `--version-juego ID --preparar-revision revision.json`. Crea la plantilla sin sobrescribir archivos. Es una evaluación pendiente, salvo si ya hay un fallo. El perfil conserva los recuentos originales y los mínimos. No lo edites para ajustar la nota. Si cambian los datos, vuelve a emitir el acta y contrasta las diferencias.
2. Registra en `autores` los identificadores de quienes propusieron o implementaron lo auditado. En `presupuestos` transcribe los límites superiores acordados antes de producir y las mediciones del contraste independiente. Se usan `maximo` y `medido` en las mismas unidades. Incluye los cuatro presupuestos y la sesión descritos abajo. Si hay condiciones con distintos límites añade pares propios. Incluye el peor caso exigido por cada límite. Añade si procede respuesta, transición o arranque. Si falta una medida conserva el valor nulo.
3. Cada rol entrega un informe Markdown o texto local y breve. Sus dos primeras líneas no vacías deben ser `Versión ID` y `Agente IDENTIFICADOR`, con los valores exactos del acta, sin prefijos de formato. Después incluye evidencia original localizable, condiciones, reproducción, hallazgos, solución o descarte y límites de lo probado. Usa rutas relativas dentro de la carpeta del acta. El orquestador transcribe cada estado sin alterar el juicio. Si motor implementó una solución puede figurar entre los autores, pero necesita un contraste ajeno al cambio. Los tres identificadores de agente deben ser distintos.
4. Repite el mismo comando sustituyendo `--preparar-revision` por `--revision`. Solo incluye `--evidencia contrastada --rendimiento cumple` cuando lo respalden las pruebas. La salida 0 comprueba la coherencia de los datos declarados. 1 indica un fallo, 2 una entrada inválida y 3 una evaluación incompleta o desactualizada. Nunca uses una salida histórica como visto bueno de una entrega nueva.

| Informe | Dictámenes independientes |
| --- | --- |
| `cumplimiento.md` | `requisitos` para encargo, mínimos y recuento correcto. `experiencia` para decisiones jugables y pérdidas al perseguir la nota. `primera_partida` para lo que alguien nuevo pudo entender, intentar y reconocer sin ayuda externa. |
| `motor.md` | `diseno` para costes previstos y recursos acotados. `eficiencia` para resultados de carga, latencia, estabilidad, reposo y salida. |
| `contraste.md` | `medicion` para reproducción independiente y beneficio de las soluciones. `regresiones` para calidad, conducta, controles y otros efectos colaterales. `estabilidad` para la sesión sostenida. `cierre_y_recuperacion` para liberación de recursos y recuperación del estado que el juego promete conservar. |

En cada campo utiliza `cumple`, `fallo` o `pendiente`. Un acta no autentica agentes ni demuestra que un informe sea veraz. El orquestador comprueba identidades y versión contra el trabajo real, contrasta presupuestos y mínimos con el encargo inicial y revisa los registros de soporte. **No aceptes declaraciones sin contrastar aunque el programa devuelva 0.** No cierres una mala experiencia comunicada por una persona basándote solo en una corrida favorable del banco.

## Evidencia de primera partida y estabilidad

**Primer uso.** Aplica la [prueba de primera partida](../../rive-onboarding/SKILL.md). Cumplimiento contrasta lo que se entendió sin pistas con la intención del equipo. Sin una observación de primer uso, deja ese dictamen pendiente. Las capturas y una secuencia automatizada sirven para verificar el funcionamiento. Tampoco conviertas el tiempo de lectura de la ayuda en progresión jugada.

**Presupuestos obligatorios.** Conserva estos cuatro pares para cada versión. Elige los límites según el equipo y el juego antes del ensayo.

| Campo | Medición |
| --- | --- |
| `cuadro_p95_ms` | Percentil 95 de presentación real durante juego activo. Excluye simulaciones sin pantalla y tiempos aislados de dibujo. |
| `memoria_pico_mib` | Máximo de la suma simultánea de memoria privada del juego y su familia. Documenta cualquier medición equivalente que exija la plataforma. |
| `crecimiento_mib` | Mayor aumento entre medianas de ventanas iguales y comparables tras el calentamiento. Usa cero si todas disminuyen. Conserva las diferencias con signo y las series en el informe. |
| `salida_ms` | Peor tiempo de cierre ordinario desde la petición hasta liberar todos los recursos propios. Incluye guardado, visor, canales y lanzador. En un anfitrión compartido mide la liberación de la sesión y sus trabajadores. |

**Sesión.** En `sesion.objetivo_s` anota la duración acordada según el riesgo y el tiempo al que apareció el síntoma. En `observado_s` registra los segundos útiles de una sesión continua. Si la prueba se corta antes, queda pendiente. No sumes sesiones tras reiniciar. Marca `comparable` únicamente si se repitieron las escenas en condiciones equivalentes. Guarda la traza y explica los huecos. Una tendencia creciente sin límite conocido exige investigación aunque siga bajo el presupuesto.

Registra en `procesos_residuales` cuántos procesos o trabajadores propios siguen vivos al vencer el plazo, antes de cualquier limpieza externa. Marca `cierre_asistido` si alguna salida ordinaria requirió forzar el cierre. Usa enteros para recuentos y booleanos JSON para indicadores. Separa las pruebas deliberadas de emergencia. La [guía de memoria y cierre](../../rive-engine/references/memoria-y-cierre.md) explica cómo comprobar recuperación y distinguir una alarma de una solución.

Las actas anteriores que carezcan de estas comprobaciones quedan pendientes al reevaluarlas. Se conserva la aritmética v4. Compara inventarios antes de reutilizar evidencia, identifica lo heredado y repite las pruebas afectadas.
