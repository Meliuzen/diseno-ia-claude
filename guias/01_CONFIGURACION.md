# Guía 1: Configuración (15 a 20 minutos)

Si no eres técnica o técnico, esta guía y el PDF de `documentacion/` son todo lo que necesitas. Ignora el resto del repositorio.

## Palabras que verás
| Palabra | Significado |
|---|---|
| Proyecto | Carpeta de Claude con sus propias reglas y archivos |
| Instrucciones | Texto que Claude lee siempre dentro del proyecto |
| Conocimiento | Archivos que Claude consulta para responder |
| Conector | Enlace de Claude con Canva, Drive u otra herramienta |
| Prompt | El texto que escribes para pedir algo |
| Brief | La descripción de lo que pide el cliente |
| Arnés | Este paquete de instrucciones y archivos |
| Kit de marca | Colores, tipografía y reglas de una marca |
| Melius / Melius GO | Melius: marca corporativa (documentos, informes). Melius GO: productos como Zenit o Clocking |

## Requisitos
- Cuenta de Claude (claude.ai) con tu correo de trabajo. Sirve el navegador o la app de escritorio; los pasos son iguales.
- Un plan que incluya **Proyectos**. Si no ves esa opción en el menú lateral: confirma que entraste con tu correo de trabajo y avisa a TI o a quien te compartió el enlace. Sin Proyectos no puedes usar el arnés completo.
- El material descargado.

## Licencias (solo para quien compra)
- Requiere un plan de pago que incluya Proyectos y conectores. Precios y alcance: verificar en claude.com/pricing, no se citan aquí porque cambian.
- Para un equipo conviene un plan de equipo (Team) con un administrador de TI que cree el proyecto una vez y lo comparta. Confirmar en la página de precios que incluya compartir proyectos y administrar conectores.
- Antes de comprar, validar con una cuenta de prueba que se puede crear el proyecto y activar un conector.

## Paso 1: descargar
1. Abre https://github.com/Meliuzen/diseno-ia-claude
2. Botón verde **Code**, luego **Download ZIP**. Descomprime el archivo.
3. De toda la carpeta solo usarás **proyecto**. Lo demás es para consulta.
Si te pide iniciar sesión en GitHub o dice "Page not found", pide que te compartan el ZIP directamente.

## Paso 2: crear el proyecto
1. En claude.ai, menú lateral, **Proyectos**, **Nuevo proyecto**.
2. Nombre: `Diseño con IA - Melius`. Descripción: Copiloto de diseño: tutor, productor y crítico.

## Paso 3: instrucciones y conocimiento
**A. Instrucciones (se pega texto).**
1. Clic derecho en `proyecto/01_INSTRUCCIONES_DEL_PROYECTO.md`, Abrir con, Bloc de notas (Windows) o TextEdit (Mac). Si TextEdit muestra barra de formato: menú Formato, Convertir en texto plano.
2. Selecciona todo y copia.
3. En el proyecto, Instrucciones, editar, pega **todo** y guarda.

**B. Conocimiento (se suben 6 archivos).**
1. En el proyecto, Conocimiento o Archivos, agregar.
2. Selecciona a la vez: `02_CONOCIMIENTO_guia`, `03_CONECTORES_Y_FLUJOS`, `04_MARCAS`, `05_RUBRICA_DE_CRITICA`, `06_BIBLIOTECA_DE_PROMPTS` y `07_CURSO_DE_PROMPTS`. El orden no importa.
3. Confirma que ves **6 archivos**. El 01 no se sube: su texto ya está en Instrucciones.

## Paso 4: probar
En un chat nuevo **dentro del proyecto** escribe: `Voy en la semana 1 y trabajo la marca Melius GO.`
Debe responder con ejercicios de la ruta de estudio de 4 semanas y cerrar con una línea que empieza por `Siguiente paso:`.

| Síntoma | Causa probable | Acción |
|---|---|---|
| No aparece "Proyectos" | El plan no lo incluye | Avisar a TI |
| Responde genérico o no conoce la semana 1 | Falta un archivo o las instrucciones están incompletas | Revisar los 6 archivos y volver a pegar todo |
| Sigue igual | Chat fuera del proyecto | Abrir chat nuevo dentro del proyecto |

## Si el resultado sale mal
1. Di qué está mal en una frase y pide un solo cambio.
2. Si ignora la marca o el formato: "Revisa las instrucciones del proyecto y rehaz la pieza con la marca [nombre]".
3. Tras 3 intentos sin mejora, abre un chat nuevo dentro del proyecto con el brief y el mejor resultado hasta ahora.
4. Si Claude da una cifra, precio o dato legal, verifícalo antes de usarlo.
5. Si sigue mal, avisa a Dirección de Diseño con una captura y lo que esperabas.
Si aparece un aviso de límite de uso, espera o avisa a TI. Un chat por entregable y una marca por chat, para que Claude no mezcle marcas.

## Dónde conseguir las herramientas de imagen y video
Claude escribe los prompts; las imágenes y videos se generan en estas herramientas. Direcciones oficiales: Nano Banana en gemini.google.com o aistudio.google.com, Flow en flow.google.com, Firefly en firefly.adobe.com. Tienen nivel gratuito con límites que cambian: verifícalos en cada sitio. Si la empresa tiene licencias de Adobe u otras, pide tu acceso a TI.

## Actualizar
Cuando el repositorio cambie, descarga de nuevo. Quita el archivo anterior (papelera) y sube el nuevo; vuelve a pegar el texto de `01_` en Instrucciones.
