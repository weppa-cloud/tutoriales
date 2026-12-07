# Prompts · Conecta Claude a Weppa sin pegar ninguna clave

El prompt del video, tal como sale del panel de Weppa. No lo copies de aquí si puedes: el botón **Copiar prompt** del panel trae siempre la versión al día.

## Prompt 1

**Conecta tu agente a Weppa** · minuto 0:41 (lo copias) y 0:54 (lo pegas)

```text
Conéctame a Weppa, un servidor MCP remoto. Datos: nombre weppa, transporte Streamable HTTP, dirección https://mcp.weppa.co/mcp, inicio de sesión OAuth. No hace falta ninguna clave: no me pidas una.

Si tienes terminal en mi equipo y permiso, agrega el servidor e instala la skill con (cd "$(mktemp -d)" && npx -y skills@1.7.4 add weppa-cloud/skills --skill '*' --yes --global). En Claude Code usa el plugin weppa@weppa. Detalles por herramienta: https://visor.weppa.co/agent-setup/prompt.md.

Si la terminal niega la red o la escritura, está aislada o en la nube, o no tienes terminal, no instales nada ni busques atajos u otros registros. Guíame un paso a la vez.

Los menús cambian. Antes de darme una ruta, búscala en la documentación oficial actual de tu herramienta. Si no puedes, usa estas y avísame que pueden estar viejas. Claude: Personalizar → Conectores → Agregar conector personalizado. ChatGPT: chatgpt.com/plugins → + → Add custom MCP server. Codex: Settings → MCP servers → Add server → Streamable HTTP, o permíteme aprobar el comando. Otra: busca MCP o Conectores en sus ajustes. Si no veo la opción, pídeme una captura y guíame con lo que veo.

Yo autorizo en Weppa. Si tu herramienta necesita una sesión nueva para ver el servidor, dímelo y dime qué escribirte después.

Conectado, si no se instaló la skill, lee skill://use-weppa/SKILL.md. No digas que quedó conectado hasta que weppa_projects_list responda.

Respóndeme en palabras simples y solo con dos partes: «Ya quedó» (lo que lograste) y «Te falta» (mis pasos, numerados). No me muestres archivos, rutas, JSON, comandos ni errores técnicos, salvo los datos que deba pegar o que yo te los pida. Si algo falló, dilo en una frase simple.
```

No hace falta pegar ninguna clave. Si tu agente te pide una, no se la des: Weppa se autoriza en el navegador.

## Prompt 2

**Comprueba que funciona** · minuto 3:29, en un chat nuevo

```text
¿Qué apps tengo en Weppa?
```
