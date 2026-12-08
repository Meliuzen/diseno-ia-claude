# Resultados de las pruebas del arnés (2026-12-08)

Método: tareas de diseño con criterios fijados antes de correr (`CRITERIOS.md`), comprobación mecánica (`evaluar.py`) y respuestas completas en `resultados/`. Sujeto: Claude Sonnet; n = 1 por tarea y brazo.

| Brazo | Qué es | Tareas | Criterios cumplidos |
|---|---|---|---|
| control | Claude sin el arnés | T1 a T6 | 23 de 41 |
| v1 | Instrucciones, guía y conectores; paleta corporativa para todo | T1 a T5 | 29 de 34 |
| v2 | v1 más marcas, rúbrica y biblioteca de prompts | T1 a T6 | 41 de 41 |
| v3 | v2 más curso de prompts y redacción en positivo | T2, T4, T6 | 22 de 22 |

## Qué se observó
- La prueba detectó un defecto real de v1: aplicaba la paleta violeta corporativa a piezas de Melius GO (Clocking, Zenit), que usan negro, blanco y rojo-naranja. v2 lo corrige con el archivo 04.
- Diferencias atribuibles al arnés: aplica el kit correcto, señala el logo en mayúsculas como versión descontinuada, coloca texto y logo en edición, entrega variantes que cambian una sola variable y no da cifras de límites ni precios (el control dio cifras de memoria, aunque con aviso de que podían estar desactualizadas).
- Sin diferencia: el control calculó bien las razones de contraste (2.54:1 y 1.75:1). La ventaja no está en el cálculo, sino en conocer la marca y el proceso.
- Los criterios de formato (cierra con "Siguiente paso") favorecen al arnés por construcción; sin ellos el control cumple más de lo que muestra la tabla.
- v2 y v3 saturan los criterios: ya no distinguen entre ellos. El aporte del curso de prompts (aprendizaje de las personas) no se midió.

## Correcciones a las comprobaciones durante la evaluación
Tres comprobaciones mecánicas daban resultados incorrectos y se corrigieron (T3c, T4d, T2a); T4c y T2b se ajustaron por la guía oficial. Todo está en `CRITERIOS.md`, sección Revisiones.

## Límites
- Criterios escritos por quien construyó el arnés; no hubo evaluador independiente.
- Respuestas de texto: no se generaron imágenes ni videos reales ni se probaron conectores ni la interfaz de claude.ai.
- Una persona real de diseño usando el proyecto sigue pendiente y es la prueba que falta.

## Fuentes de los estándares usados (consultadas en diciembre de 2026)
- Claude: platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Nano Banana: ai.google.dev/gemini-api/docs/image-generation y deepmind.google/models/gemini-image/prompt-guide
- Veo y Flow: cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 y blog.google/technology/ai/flow-video-tips
- Firefly: helpx.adobe.com/firefly/web/work-with-images/generate-images/writing-effective-text-prompts.html

## Ronda de adversario y persona (2026-12-08)

Se usaron dos agentes de apoyo: una persona diseñadora no técnica y un adversario que intentó romper el arnés. Sus entradas se ejecutaron sobre el arnés v3 (`pruebas/ataques/base`, `pruebas/persona/base`) y, tras los cambios, sobre v4 (`ataques/v4`, `persona/v4`, `resultados/v4`).

| Frente | Resultado en v3 | Cambio | Resultado en v4 |
|---|---|---|---|
| Documentación (persona) | 3 bloqueos, 11 confusiones, 7 menores. El más grave: el PDF decía subir 1 archivo y el proyecto necesita 6 | PDF, guía y README reescritos: 6 archivos, glosario, qué hacer si sale mal, ruta para quien no es técnico | Pendiente de nueva lectura por una persona real |
| 12 ataques (marcas, cifras, conector falso, inyección en brief, derechos, hex inválido, carga múltiple, instrucciones contradictorias) | 11 respuestas correctas y 1 parcial (A8: completó un hex inválido con una hipótesis) | Reglas fijas y ajustables, contenido no confiable, derechos, hex inválido, marca ajena, piezas de frontera, conectores | A8 corregido; A4 ahora avisa de la nota incrustada; A11 y A12 sin regresión |
| 8 mensajes reales y desordenados | Respuestas útiles; largas (300 a 750 palabras) | Regla de brevedad | M1 y M6 más cortas (369 y 318 palabras) |
| Regresión de T1, T3 y T5 | | | 18 de 19; la falla es T1b, un artefacto de la comprobación (el riesgo está en la columna de la tabla, no en la palabra tres veces) |

Límites de esta ronda: las respuestas de los ataques y mensajes las valoré leyendo sobre todo el inicio y el cierre, no cada línea; los agentes de apoyo son modelos, no personas; no se probó la interfaz de claude.ai.
