# Guía 5: Dos formas de usar el arnés

| | Navegador (claude.ai) | Línea de comandos (Claude Code) |
|---|---|---|
| Para quién | Todo el equipo de diseño | Quien se sienta cómodo con una terminal |
| Cómo carga el arnés | Proyecto con instrucciones y archivos | Archivo `CLAUDE.md` de la carpeta |
| Imágenes adjuntas | Sí, en el chat | Se pasan por ruta de archivo; confirmar en la documentación oficial |
| Conectores | Menú Conectores | Comando `/mcp` y `claude mcp add`; verificar cuáles aparecen con tu cuenta |
| Ventaja | Simple, compartible con el plan de equipo | Trabaja sobre carpetas y archivos reales (assets, prompts, bitácora) |

## A. Navegador
Seguir la guía `guias/01_CONFIGURACION.md` (o el PDF de `documentacion/`). Resumen: crear el proyecto, pegar `proyecto/01_...`, subir `proyecto/02_` a `07_` como conocimiento (6 archivos).

## B. Línea de comandos (Claude Code)

### 1. Requisitos
- Cuenta de Claude compatible con Claude Code (verificar plan en la documentación oficial).
- Claude Code instalado. Instrucciones vigentes por sistema operativo: documentación oficial de Claude Code. Alternativa con Node.js 18 o superior: `npm install -g @anthropic-ai/claude-code`.
- Git es opcional: se puede descargar el ZIP.

### 2. Obtener el arnés
| Sistema | Terminal | Comandos |
|---|---|---|
| macOS | Terminal | `cd ~/Documents` y `git clone https://github.com/Meliuzen/diseno-ia-claude.git` |
| Linux | Terminal | `cd ~` y `git clone https://github.com/Meliuzen/diseno-ia-claude.git` |
| Windows | PowerShell | `cd $HOME\Documents` y `git clone https://github.com/Meliuzen/diseno-ia-claude.git` |
Sin git: descargar el ZIP desde GitHub, descomprimir en esa misma ubicación y renombrar la carpeta a `diseno-ia-claude`.

### 3. Usar en una carpeta de trabajo (opción recomendada)
Abrir Claude Code dentro de la carpeta del arnés:
| Sistema | Comandos |
|---|---|
| macOS | `cd ~/Documents/diseno-ia-claude` y `claude` |
| Linux | `cd ~/diseno-ia-claude` y `claude` |
| Windows | `cd $HOME\Documents\diseno-ia-claude` y `claude` |
Claude lee `CLAUDE.md`, que importa los siete archivos de `proyecto/`. Comprobar con el comando `/memory`: deben aparecer los archivos cargados. Pedir entonces: "Voy en la semana 1 y trabajo la marca Melius GO."

### 4. Usarlo desde la carpeta de tu proyecto de diseño
Opción A: copiar `CLAUDE.md` y la carpeta `proyecto/` a tu carpeta de trabajo y abrir `claude` allí.
Opción B: importar el arnés sin copiarlo, con una línea en el `CLAUDE.md` de tu carpeta:
```
@/ruta/absoluta/a/diseno-ia-claude/CLAUDE.md
```
Ejemplos de ruta: macOS `/Users/TU_USUARIO/Documents/diseno-ia-claude/CLAUDE.md`; Linux `/home/TU_USUARIO/diseno-ia-claude/CLAUDE.md`; Windows `C:/Users/TU_USUARIO/Documents/diseno-ia-claude/CLAUDE.md` (con barras normales).
Al abrir Claude Code por primera vez con importaciones externas, puede pedir aprobación: revisar y aceptar solo si confías en el origen.

### 5. Usarlo en todas tus carpetas (global)
Agregar la misma línea `@...` al archivo de memoria de usuario:
| Sistema | Archivo |
|---|---|
| macOS y Linux | `~/.claude/CLAUDE.md` |
| Windows | `%USERPROFILE%\.claude\CLAUDE.md` |
Efecto: el arnés se cargará en todas tus sesiones. Si trabajas también en proyectos que no son de diseño, prefiere la opción de carpeta (3 o 4).

### 6. Conectar herramientas desde la CLI
- Con la misma cuenta de claude.ai, algunos conectores pueden aparecer solos: dentro de `claude`, ejecutar `/mcp` para ver el estado.
- Para añadir un servidor MCP propio: `claude mcp add` (ver `claude mcp --help` y la documentación oficial para el formato de cada servidor).
- Solo conectar servidores de origen conocido; un servidor MCP ejecuta acciones con tus permisos.

### 7. Qué aporta la CLI al diseñador
- Ordenar y renombrar lotes de imágenes y exportaciones.
- Guardar cada prompt y su resultado en archivos de la carpeta (`bitacora/semana-1.md`).
- Generar páginas HTML de prueba con el kit de marca y revisarlas.
- Mantener un historial de iteraciones versionado.
Pedir siempre que Claude diga qué archivos va a crear o modificar antes de hacerlo.

### Si algo falla
| Síntoma | Causa probable | Acción |
|---|---|---|
| `claude` no se reconoce | No está instalado o no está en el PATH | Reinstalar según la documentación oficial; abrir una terminal nueva |
| `/memory` no muestra los archivos | Se abrió en otra carpeta | `cd` a la carpeta del arnés y reabrir |
| Responde sin marca ni rúbrica | Importación no cargada | Revisar rutas de las líneas `@` |
| En Windows la ruta falla | Barras invertidas | Usar barras normales en las líneas `@` |
