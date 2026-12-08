# Informe de usabilidad, persona Lucía (diseñadora, semana 1, sin perfil técnico)

Documentos leídos: README.md, guias/01_CONFIGURACION.md y el PDF de la guía. Clasificación: Bloquea (no puedo continuar o termino con algo roto sin saberlo), Confunde (avanzo con duda o error probable), Menor.

Total: 3 Bloquea, 11 Confunde, 7 Menor.

## Bloquea

**B1. Los tres documentos no dicen lo mismo sobre qué archivos subir.**
- PDF (p. 3 y 6): la carpeta `proyecto` tiene 3 archivos (01, 02, 03). Se sube `02`; `03` es "opcional". No menciona 04 a 07.
- `01_CONFIGURACION.md` (pasos 5 y 6): se suben 02 y además 03 a 07 (seis archivos). 03 no es opcional.
- README: dice que 02 "se sube como archivo de conocimiento" y que 03 a 07 son "referencia" o plantillas, sin decir si se suben. Remite a la guía md, pero la jefa me mandó el PDF.
- Consecuencia: si sigo el PDF, no subo `04_MARCAS`. El test de verificación pide "la marca Melius GO", que vive en 04. Claude respondería genérico, y el remedio del PDF ("revisa que 02 esté subido") no lo arregla. Quedo convencida de que la configuración falló o de que yo hice algo mal.
- Orden: ningún documento dice si importa. Tampoco el límite de archivos o tamaño.
- Corrección (misma en PDF, guía y README): "En Conocimiento del proyecto sube estos 6 archivos, en cualquier orden: 02_CONOCIMIENTO_guia, 03_CONECTORES_Y_FLUJOS, 04_MARCAS, 05_RUBRICA_DE_CRITICA, 06_BIBLIOTECA_DE_PROMPTS y 07_CURSO_DE_PROMPTS. El archivo 01 no se sube: su contenido se pega en Instrucciones. Puedes seleccionar los seis a la vez. Al terminar debes ver 6 archivos en la lista." En el PDF, la lista de la p. 3 debe mostrar 01 a 07, no solo 01 a 03.

**B2. Plan sin Proyectos: la guía solo dice "avisa a TI".**
- No sé quién es TI en mi primera semana, ni cómo contactarlo (correo, chat). No sé si mi cuenta es personal o de la empresa. No hay alternativa mientras tanto, y la guía no distingue entre "el plan no tiene Proyectos" y "la interfaz cambió de nombre".
- Corrección (texto): "Si no ves Proyectos: 1) confirma que entraste con tu correo de trabajo y no con uno personal; 2) escribe a [correo o canal de TI] con el asunto 'Claude: sin Proyectos'; 3) mientras tanto, abre un chat normal, pega al inicio el contenido de 01_INSTRUCCIONES_DEL_PROYECTO.md y adjunta 02 y 04 (menos completo: sin conectores y debes repetirlo en cada chat)." Si esa alternativa no existe, decirlo: "sin Proyectos no puedes usar el arnés; espera a TI".

**B3. Callejón sin salida cuando el resultado sale mal.**
- Solo hay tres síntomas con una acción cada uno ("vuelve a pegar"). Si lo repito y sigue genérico, no hay siguiente paso ni persona a quien escribir.
- Nada sobre fallas del uso diario: imagen que no se parece a lo pedido, Claude que inventa un dato, que ignora la marca, que "se olvida" a mitad del chat, límite de uso alcanzado, archivo rechazado por tamaño, conector que pide permisos y falla. Lo único cercano es "repite hasta 3 veces", sin decir qué hacer si a la tercera sigue mal.
- Corrección (texto, para guía y PDF): "Si el resultado sale mal: 1) di qué está mal en una frase y pide un solo cambio; 2) si ignora la marca o el formato, escribe 'Revisa las instrucciones del proyecto y rehaz la pieza con la marca [nombre]'; 3) si tras 3 intentos no mejora, abre un chat nuevo dentro del proyecto con el brief y el mejor resultado hasta ahora; 4) si Claude da una cifra, precio o dato legal, no lo uses sin verificarlo; 5) si sigue mal, manda a [contacto de Dirección de Diseño] la captura del chat y qué esperabas. Si ves un aviso de límite de uso, espera o avisa a TI."

## Confunde

**C1. Acceso al repositorio.** Si el repo fuera privado, el enlace pide iniciar sesión en GitHub o da 404 y no tengo cuenta. El PDF solo cubre "si ves Public". Corrección: "Si ves 'Page not found' o te pide iniciar sesión en GitHub, escribe a [contacto]: necesitas que te compartan el archivo ZIP directamente."

**C2. Dos guías, dos puntos de entrada.** El README (lo primero que veo en GitHub) está redactado para técnicos (git clone, Raw, "Carga el arnés en Claude Code", rutas de carpetas) y manda a `guias/01_CONFIGURACION.md`. La jefa me dio el PDF. Corrección, al inicio del README: "Si no eres técnica, abre solo documentacion/Melius_Guia_Configuracion_Diseno_IA_2026-12-08.pdf y sigue ese documento. Ignora el resto de esta página."

**C3. Contradicción de descarga.** README ofrece git clone y Raw; el PDF dice "No uses git clone". Tras descomprimir veo carpetas `guias`, `pruebas`, `ejemplos`, `documentacion`, `proyecto` y el PDF solo habla de `proyecto`. Corrección: "De toda la carpeta solo necesitas la carpeta proyecto. Lo demás es para consulta."

**C4. Vocabulario no explicado.** Proyecto de Claude, Conocimiento, Instrucciones, conector, prompt, brief, repositorio, Raw, ZIP, git, arnés, kit de marca, rúbrica, Nano Banana, Flow, Firefly, CLI. Entiendo Canva y Figma. Corrección: añadir un recuadro "Palabras que verás": Proyecto = carpeta de Claude con sus propias reglas y archivos; Instrucciones = texto que Claude lee siempre; Conocimiento = archivos que Claude consulta; Conector = enlace de Claude con Canva, Drive u otra herramienta; Prompt = el texto que escribes para pedir algo; Arnés = el conjunto de instrucciones y archivos de este material (usar "el paquete" o definirlo).

**C5. Abrir archivos `.md`.** El PDF dice abrir con Bloc de notas o TextEdit. En Windows `.md` no tiene programa por defecto y debo elegir "Abrir con". En Mac, TextEdit puede mostrar formato enriquecido o pedir convertir. Corrección: "Clic derecho en el archivo, Abrir con, Bloc de notas (Windows) o TextEdit (Mac). Si TextEdit muestra una barra de formato, menú Formato, Convertir en texto plano, antes de copiar."

**C6. Qué pegar exactamente en Instrucciones.** La guía md dice "sin el título ni la línea inicial entre paréntesis"; el PDF dice "pega el texto completo" y "Pega todo". Dudo cuál es correcta. Además la descripción del md aparece entre comillas: no sé si pegar las comillas. Corrección: una sola regla en ambos: "Copia todo desde la primera línea después del título. Si no sabes cuál es el título o la línea entre paréntesis, pega todo: funciona igual". Y la descripción sin comillas.

**C7. Menús del PDF vagos.** "Busca Conocimiento o Archivos", "busca Instrucciones y haz clic en editar", "agregar". Sin capturas de Claude (la única captura es de GitHub). Corrección: agregar capturas del panel derecho del proyecto con los puntos marcados y los nombres actuales de los botones.

**C8. Verificación sin contexto.** "Voy en la semana 1": no sé qué es la semana 1 ni la ruta de estudio. "Siguiente paso" no sé si debe verse como un título o una frase. Corrección: "Debe responder con una lista de ejercicios y terminar con una línea que empieza por 'Siguiente paso:'. Si responde 'no sé qué es la semana 1', falta subir el archivo 02."

**C9. Qué marca es la mía.** Melius, Melius GO, Meliuzen, Melius Services, Zenit, Legacy: la guía usa nombres distintos y no explica cuál escoger según el cliente. Corrección: tabla de una línea: "Marca de la empresa = Melius; producto X = Melius GO; escribe siempre el nombre al inicio del chat." (Confirmar con Diseño.)

**C10. Conectores bajo plan de equipo.** Dice entrar a Configuración, Conectores, Conectar. En un plan de equipo el administrador puede haber desactivado los conectores o requerir su aprobación. "Lista mis diseños recientes" solo aplica a Canva o Figma; con Drive no tiene sentido. "15 minutos" no contempla esto. Corrección: "Si el botón Conectar no aparece o dice 'solicitar acceso', pide a TI que habilite el conector. Prueba de solo lectura por herramienta: Canva 'Lista mis diseños recientes'; Drive 'Lista los archivos de mi carpeta X'."

**C11. Dónde consigo Nano Banana, Flow y Firefly.** Se mencionan como si ya las tuviera; no hay enlaces, ni indica si la empresa me da cuenta, ni qué es "nivel gratuito con límites". Corrección: lista con enlace oficial de cada una y "pide a [contacto] tu acceso si la empresa tiene licencia".

## Menor

- **M1.** "Actualizar: reemplazar el archivo en Conocimiento" sin decir cómo (borrar el viejo, subir el nuevo) ni cómo saber que cambió. Texto: "Quita el archivo anterior (icono de papelera) y sube el nuevo con el mismo nombre."
- **M2.** "Un chat por entregable y una marca por chat" aparece sin razón; añadir "porque Claude mezcla marcas si hay varias".
- **M3.** Página 13 del PDF (n = 1, brazos, control, arnés v1 a v3) es jerga de evaluación irrelevante para mí. Moverla a un anexo o quitarla del PDF para diseñadoras.
- **M4.** Página 14 Windows: "cd $HOME\Documents y git clone la misma URL" es una frase incompleta. Quitar del PDF o poner los comandos completos en dos líneas separadas.
- **M5.** No hay correo, canal ni nombre de contacto ("Dirección de Diseño o TI"). Añadir correo o canal en el PDF y la guía.
- **M6.** Se asume navegador; si tengo la app de escritorio de Claude, no se dice si sirve. Texto: "Puedes usar la app de escritorio o el navegador; los pasos son iguales."
- **M7.** La sección "Licencias (para quien compra)" aparece en una guía de configuración para quien usa; separar en un documento para compradores o marcarla "Si no compras licencias, sáltala".
