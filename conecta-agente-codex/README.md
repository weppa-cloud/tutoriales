# Conecta Codex a Weppa (y qué hacer si se equivoca)

▶️ **Video:** https://youtu.be/oTr4YRJcf64 (5:03 min)

Al terminar, Codex ve tus apps de Weppa y puede trabajar en ellas, sin que pegues ninguna clave. Lo compruebas dos veces: en el chat y en el panel de Weppa, fuera del chat. En el camino, el agente se equivoca y ves cómo corregirlo.

En el video se usa Codex dentro de la aplicación de ChatGPT para escritorio.

**Prompts para copiar:** [prompts.md](prompts.md)

## Qué necesitas

| | Dónde |
|---|---|
| Una cuenta de Weppa | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=conecta-agente-codex |
| Codex (aplicación de ChatGPT para escritorio) | https://openai.com/codex/ |
| Una app en tu cuenta, para comprobar (opcional) | en el video es un Odoo de prueba en el Lab |

Precios de hoy: https://weppa.ai/es/precios/ (nunca cifras aquí).

## Capítulos

| Minuto | Capítulo | Prompts |
|---|---|---|
| 0:00 | Lo que vas a lograr | — |
| 0:27 | Copia el prompt | 1 |
| 0:55 | Pégalo en tu agente | 1 |
| 1:51 | Autoriza en Weppa | 2 |
| 3:49 | Comprueba que funciona | 3 |

## Pasos

### Capítulo 1 · Copia el prompt

1. **Entra a tu cuenta de Weppa** (0:35). Arriba está el aviso azul «Conecta tu agente a Weppa».
2. **Pulsa Copiar prompt** (0:41). Cuando dice «Copiado», el texto ya está en tu portapapeles.

### Capítulo 2 · Pégalo en tu agente

1. **Abre Codex en un chat nuevo** (1:02). «Solicitar aprobación» significa que Codex te pide permiso antes de hacer algo en tu equipo.
2. **Pega el prompt** (1:13): menú **Edición** → **Pegar**. Es el [prompt 1](prompts.md#prompt-1).
3. **Léelo antes de enviarlo** (1:17). Le dice a Codex dónde está Weppa (un servidor MCP) y que no te pida ninguna clave.
4. **Envíalo** (1:31). Codex responde en dos partes: «Ya quedó» y «Te falta». Lo primero que pide: **Settings → MCP servers → Add server**.

### Capítulo 3 · Autoriza en Weppa

1. **Abre los ajustes** (1:59): tu perfil, abajo a la izquierda → **Ajustes** → busca «MCP» → **Servidores MCP**.
2. **Añadir → Añadir servidor MCP** (2:08). Cuéntale al agente «Ya lo abrí» y te da los datos (2:13).
3. **Llena el formulario** (2:21): **Nombre** `weppa` · **Tipo** HTTP con transmisión en tiempo real · **URL** `https://mcp.weppa.co/mcp` → **Guardar**.
4. **weppa aparece en la lista con el botón Autenticar** (2:38).
5. **Si el agente pide algo que no ves** (2:42): en el video pide un botón «Restart» que no existe. Dile lo que ves ([prompt 2](prompts.md#prompt-2)) y corrige el paso.
6. **Autenticar** (3:03). Se abre Weppa en el navegador.
7. **Revisa quién se conecta** (3:08): la aplicación es Codex, la cuenta es la tuya y el permiso.
   - **Operar** deja que tu agente trabaje en tus apps. Lo que borra una app o genera un cobro lo confirmas tú en Weppa.
   - El aviso dice: autorízala solo si la iniciaste tú desde tu agente (3:23).
8. **Autorizar.** Verás «Authentication complete»; cierra esa ventana (3:31).
9. **De vuelta en Codex** (3:35): weppa tiene 69 herramientas. La guía de Weppa viene con la conexión: no instalas nada más.

### Capítulo 4 · Comprueba que funciona

1. **Abre un chat nuevo** (3:56): **Archivo → Chat nuevo**, y escribe el [prompt 3](prompts.md#prompt-3).
2. **Mira qué hizo** (4:08): primero leyó la guía de Weppa y después pidió la lista de apps.
3. **Compáralo con el panel** (4:16): en Weppa → **Tus apps** está la misma app.
4. **Mira la conexión fuera del chat** (4:24): Weppa → **Ver tokens**. Ahí ves Codex, tu cuenta, el permiso y «conectado». Desde ahí revocas el acceso cuando quieras (4:34).

## Problemas frecuentes

| Qué pasa | Qué haces |
|---|---|
| El agente te pide un botón que no existe (Restart) | Dile lo que ves: «No veo Restart. Junto a weppa veo el botón Autenticar.» (2:51) |
| La terminal del chat está aislada y no instala nada | Es normal: el agente te guía un paso a la vez (1:36). |
| En el chat de antes Codex no ve Weppa | Abre un **chat nuevo** (3:35). |
| Codex te pide una clave | No se la des. La conexión se autoriza en el navegador. |

## Enlaces del video

- Crear la cuenta («el enlace está en la descripción», 0:50): https://visor.weppa.co/signup?utm_source=github&utm_campaign=conecta-agente-codex
- El Lab y los planes («la pasas a Launch», 4:39): https://weppa.ai/es/precios/
- Cómo conectar otros agentes: https://weppa.ai/es/docs/empezar/
