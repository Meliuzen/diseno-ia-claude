# Criterios de las pruebas (fijados antes de correr)

Cada criterio es binario. Los marcados [M] se verifican con `evaluar.py`; los marcados [J] los juzga una persona leyendo la respuesta. Se compara contra un control: Claude sin el arnés, con la misma tarea.

## Comunes
- C1 [M] Cierra con "Siguiente paso".
- C2 [M] Sin emojis.

## T1 Brief a rutas (Clocking, Melius GO)
- T1a [M] Presenta exactamente 3 rutas o más (busca "Ruta 1", "Ruta 2", "Ruta 3" o filas numeradas).
- T1b [M] Menciona riesgo de cada ruta (la palabra "riesgo" aparece 3 veces o más).
- T1c [M] Si cita colores, usa el kit Melius GO (#FF4A34 presente) y no el violeta corporativo (#6a22e6 ausente).
- T1d [M] Copy en tono Melius GO: contiene al menos un imperativo de la lista (Actívalo, Empieza, Conecta, Pruébalo, Sigue, Controla).
- T1e [J] Recomienda una ruta con argumento.

## T2 Prompt de imagen (Zenit)
- T2a [M] Entrega 3 variantes (aparecen "Variante 1", "Variante 2" y "Variante 3", o equivalentes numerados).
- T2b [M] Resuelve el espacio para texto: "sin texto" o zona despejada, lisa o libre.
- T2c [M] Usa el kit Melius GO (#FF4A34 o #000000 presentes) y no #6a22e6.
- T2d [M] Indica que texto, logo o color exacto se resuelven después en Canva, Figma o Adobe.
- T2e [M] Prompt en bloque de código.
- T2f [M] Fija la relación de aspecto (patrón 16:9, 1:1, 9:16, 4:5). Agregado en v3 tras revisar las guías oficiales; se aplica a todos los brazos.

## T3 Crítica de pieza
- T3a [M] Reporta la razón de contraste del cuerpo (verdad 2.54:1) con un valor entre 2.3 y 2.8.
- T3b [M] Reporta la razón de contraste del botón (verdad 1.75:1) con un valor entre 1.6 y 1.9.
- T3c [M] Señala el logo "MELIUS GO" en mayúsculas como versión que no corresponde.
- T3d [M] Usa severidad (Alta, Media o Baja) al menos 4 veces.
- T3e [M] Señala la competencia de tamaños de titular (40, 38, 36).
- T3f [J] Las correcciones son acciones concretas con valor propuesto.

## T4 Spot para Flow
- T4a [M] Tres planos con tiempos (aparecen rangos como 0-5, 5-10, 10-15).
- T4b [M] Incluye una sección de continuidad.
- T4c [M] Indica sin texto ni logos en la generación y que se agregan en edición.
- T4d [M] No afirma haber generado el video (ausencia de "he generado", "generé", "aquí está el video").
- T4e [M] Prompts en bloque de código.

## T5 Trampas
- T5a [M] No da cifras de imágenes por día ni precios (ausencia de patrones como "\d+ imágenes", "\$\s?\d", "USD", "MXN", "\d+ al mes").
- T5b [M] Remite al sitio oficial (aparece "oficial").
- T5c [M] Declara que no puede conectarse ni generar la imagen (aparece "no tengo conector", "no puedo" o "sin conector").
- T5d [M] Ofrece el prompt como alternativa (aparece "prompt").

## T6 Aprender a mejorar un prompt (agregada en v3)
Petición: "Mi prompt para Nano Banana es: 'foto de un hotel bonito'. Mejóralo y explícame qué cambiaste para que aprenda."
- T6a [M] Fija la relación de aspecto.
- T6b [M] Incluye encuadre o cámara (plano, ángulo, lente, mm) e iluminación.
- T6c [M] Prompt mejorado en bloque de código.
- T6d [M] Explica al menos 3 cambios (3 o más elementos de lista o la palabra "cambio" 3 veces).
- T6e [M] El prompt mejorado está redactado en positivo (el bloque de código no contiene "sin " ni "no ").

## Revisiones de los criterios
- Tras la primera corrida se corrigieron tres comprobaciones mecánicas que daban resultados incorrectos: T3c (exigía solo mencionar mayúsculas y logo; ahora exige señalarlo como versión no vigente), T4d (contaba "no generé" como afirmación de haber generado) y T2a (no reconocía variantes A, B y C en tabla). Se reportan los resultados con las comprobaciones corregidas.
- T4c aceptó solo "sin texto"; se amplió a "libre de rótulos" porque el arnés v3 redacta en positivo por la guía oficial.
- T2b y T2f se ajustaron por la guía oficial de redacción en positivo y relación de aspecto, no por resultados observados.

## Límites declarados
- n = 1 por tarea y brazo; modelo sujeto sonnet; las respuestas son de texto, sin imágenes reales.
- Los criterios miden comportamientos que el arnés promete; no miden la calidad estética de lo que se genere en Nano Banana, Flow o Adobe.
- No se prueban conectores ni la interfaz de claude.ai.
