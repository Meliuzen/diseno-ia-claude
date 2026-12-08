# Guía 1: Configuración (15 minutos)

## Requisitos
- Cuenta en claude.ai. Los Proyectos y los conectores dependen del plan; confirmar en Configuración o con TI qué incluye el plan de la persona.
- Navegador actualizado (Chrome, Edge o Safari).
- Los archivos de este repositorio descargados (ver README).

## Pasos
1. Entrar a claude.ai e iniciar sesión.
2. Menú lateral, **Proyectos**, **Nuevo proyecto**. Nombre sugerido: `Diseño con IA - Melius`.
3. Descripción: "Copiloto de diseño: tutor, productor y crítico".
4. En **Instrucciones del proyecto** pegar el contenido completo de `proyecto/01_INSTRUCCIONES_DEL_PROYECTO.md` (sin el título ni la línea inicial entre paréntesis).
5. En **Conocimiento del proyecto** subir `proyecto/02_CONOCIMIENTO_guia.md`.
6. Opcional: subir también `proyecto/03_CONECTORES_Y_FLUJOS.md` para que Claude conozca los flujos.
7. Guardar.

## Verificación
Abrir un chat dentro del proyecto y escribir: `Voy en la semana 1 y trabajo la marca Melius GO.` Claude debe responder con ejercicios de la semana 1 y terminar con "Siguiente paso". Si responde genérico, revisar que las instrucciones se pegaron completas.

## Problemas comunes
| Síntoma | Causa probable | Acción |
|---|---|---|
| No aparece "Proyectos" | El plan no lo incluye | Pedir a TI revisar el plan |
| Claude ignora la guía | Archivo no subido al proyecto | Subir `02_` en Conocimiento |
| Responde sin "Siguiente paso" | Instrucciones truncadas | Volver a pegar completas |

## Actualizar
Cuando el repositorio cambie, descargar de nuevo y reemplazar el archivo en Conocimiento y el texto en Instrucciones.
