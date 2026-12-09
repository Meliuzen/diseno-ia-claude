# Curso de prompts para diseño (6 módulos + práctica)

Basado en las guías oficiales de cada herramienta, consultadas en diciembre de 2026. Los nombres de modelo y las funciones cambian con frecuencia: confirmar en la fuente antes de depender de un detalle.

Fuentes:
- Claude: platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Nano Banana: ai.google.dev/gemini-api/docs/image-generation; deepmind.google/models/gemini-image/prompt-guide
- Veo y Flow: cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1; blog.google/technology/ai/flow-video-tips
- Firefly: helpx.adobe.com/firefly/web/work-with-images/generate-images/writing-effective-text-prompts.html

## Módulo 1. Principios que valen para todo
1. Describe la escena, no una lista de palabras clave. Las guías de imagen indican que los párrafos descriptivos rinden más que etiquetas sueltas.
2. Di para qué sirve la pieza. "Hero de banner para un hotel, con zona despejada para el titular" produce mejor composición que "foto de hotel".
3. Redacta en positivo. En lugar de excluir, describe lo que sí debe haber: "una calle vacía y desierta" en vez de "sin coches". Aplica a imagen y a video.
4. Una intención por prompt. Adobe advierte que sobrecargar un prompt no mejora el resultado; refina por iteraciones.
5. Evita instrucciones en conflicto (por ejemplo, pedir fotorrealismo y un estilo de caricatura).
6. Itera en conversación y cambia una variable a la vez, para saber qué produjo el efecto.
7. Lo exacto (texto, logo, color de marca) se resuelve en edición con el kit de marca; el generador aproxima.

## Módulo 2. Claude: briefs, rutas y críticas
Principios de las guías oficiales de Claude: ser claro y directo, dar el contexto o la razón de la instrucción, usar de 3 a 5 ejemplos dentro de etiquetas `<example>` y separar partes con etiquetas XML descriptivas (la guía usa `<example>`; sirven nombres descriptivos como `<ejemplo>`).

Prompt débil:
```
Dame ideas para el banner de Zenit.
```
Prompt fuerte:
```
<contexto>Zenit es un producto de Melius GO para hoteles. Público: gerentes de hoteles medianos en México. Canal: LinkedIn. Objetivo: que pidan una demo.</contexto>
<tarea>Propón 3 rutas creativas distintas entre sí. Para cada una: idea, mensaje principal (máximo 8 palabras), riesgo y cuándo elegirla. Cierra con tu recomendación y por qué.</tarea>
<restricciones>Tono Melius GO: de tú, frases cortas, verbos en imperativo. Kit de color Melius GO.</restricciones>
<ejemplo>Mensaje: "Llena habitaciones sin perseguir reservas."</ejemplo>
```
Crítica con rúbrica:
```
<pieza>[adjunta la imagen o pega la especificación con hex y tamaños]</pieza>
<tarea>Critica la pieza con la rúbrica del archivo 05. Calcula la razón de contraste con los hex. Tabla: criterio, observación, severidad, corrección. Cierra con las 2 correcciones de mayor impacto.</tarea>
```
Ejercicio: reescribe un prompt tuyo con etiquetas como esas y compara la respuesta con la del prompt original.

## Módulo 3. Nano Banana: imagen
Estructura recomendada: sujeto, acción, entorno, estilo, encuadre de cámara, iluminación, ambiente, formato (indica la relación de aspecto, por ejemplo 16:9). Para edición: di qué se conserva y qué cambia.

Prompt débil:
```
Hotel bonito para banner, sin texto.
```
Prompt fuerte:
```
Fotografía editorial de la recepción de un hotel boutique al amanecer. Una recepcionista sonríe y revisa una tableta detrás del mostrador de madera clara. Plano medio ligeramente contrapicado, lente de 35 mm, luz natural cálida que entra por ventanales a la izquierda. Ambiente sereno y moderno. El tercio derecho de la imagen queda como pared lisa y despejada. Relación de aspecto 16:9.
```
Variantes que cambian una sola cosa: (1) encuadre general del lobby, (2) encuadre detalle de las manos con la tableta, (3) misma escena al atardecer.

Edición con referencia:
```
Usa la imagen adjunta. Conserva exactamente el rostro, la ropa y la postura. Cambia solo el fondo por un lobby moderno con luz de tarde. Mantén la misma iluminación sobre la persona.
```
Texto dentro de la imagen: las guías indican poner el texto entre comillas y describir la tipografía. Para piezas de marca, mejor generar la escena sin texto y colocar el titular en Canva, Figma o Adobe con Poppins y el kit.

## Módulo 4. Flow (Veo): video
Fórmula oficial de la guía de Veo 3.1: cinematografía, sujeto, acción, contexto, estilo y ambiente. La cinematografía (tipo de plano y movimiento de cámara) es la palanca más fuerte para el tono. Con un fotograma de partida, la imagen manda sobre personaje, iluminación y estilo, así que el prompt se enfoca en el movimiento. Mantén cada clip centrado en una sola escena; el diálogo largo puede no caber en un clip corto.

Prompt débil:
```
Un dueño de taller usando una app, que se vea moderno.
```
Prompt fuerte (plano 1 de 3):
```
Plano medio con cámara fija a la altura de los ojos. Parte del fotograma adjunto: el dueño de un taller mecánico sonríe mirando su celular. Mueve apenas la cabeza hacia la pantalla y levanta las cejas con agrado. Taller luminoso al fondo, desenfocado. Luz natural cálida, ritmo calmado.
```
Plano 2: "Plano detalle sobre el hombro: el pulgar toca la pantalla del celular y aparece una lista de empleados con marca de asistencia." Plano 3: "Plano general: el dueño cruza los brazos y sonríe mientras dos mecánicos trabajan detrás."
Continuidad: repite en cada plano el personaje, la ropa, la luz y la paleta. Texto en pantalla, logo y llamado a la acción se agregan en edición.

## Módulo 5. Firefly: producción
Fórmula de Adobe: tipo de imagen, sujeto, acción, ángulo, iluminación, fondo, color y estilo; cuantos más elementos, más preciso. No uses verbos como "genera" o "crea" al inicio. Si una imagen casi sirve, usa la edición en lugar de regenerar. En video, estructura: tipo de plano, personaje, acción, lugar y estética; cada generación es independiente.

Ejemplo:
```
Fotografía de producto, un celular sobre una mesa de taller con una pantalla que muestra una lista de asistencia. Ángulo cenital, luz suave lateral, fondo de madera desenfocado, tonos neutros con un acento rojo-naranja, estilo limpio y comercial.
```

## Módulo 6. Bucle de iteración
1. Prompt inicial con estructura.
2. Revisar contra la rúbrica del archivo 05.
3. Cambiar una variable.
4. Guardar el prompt que funcionó y el motivo en la bitácora.
5. Después de 3 iteraciones sin mejora, cambiar de enfoque (otro encuadre o referencia), no seguir puliendo.

## Práctica final
Entregable: una pieza de marca (kit Melius GO) con su flujo documentado: brief con Claude, imagen en Nano Banana, 3 planos en Flow, ajuste en Firefly o Adobe, maquetación con texto y logo. Se evalúa con la rúbrica del archivo 05 y con la bitácora de prompts.
