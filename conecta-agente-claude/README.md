# Conecta Claude a Weppa sin pegar ninguna clave

▶️ **Video:** https://youtu.be/B2larR7vfrE (4:43 min)

Al terminar, Claude ve tus apps de Weppa y puede trabajar en ellas, sin que pegues ninguna clave. Lo compruebas dos veces: en el chat y en el panel de Weppa, fuera del chat.

En el video se usa Claude Desktop. En claude.ai el camino es parecido; si no ves la opción, pídele a Claude que te guíe con una captura.

**Prompts para copiar:** [prompts.md](prompts.md)

## Qué necesitas

| | Dónde |
|---|---|
| Una cuenta de Weppa | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=conecta-agente-claude |
| Claude Desktop | https://claude.ai/download |
| Una app en tu cuenta, para comprobar (opcional) | en el video es un Odoo de prueba en el Lab |

Precios de hoy: https://weppa.ai/es/precios/ (nunca cifras aquí).

## Capítulos

| Minuto | Capítulo | Prompts |
|---|---|---|
| 0:00 | Lo que vas a lograr | — |
| 0:27 | Copia el prompt | 1 |
| 0:54 | Pégalo en tu agente | 1 |
| 1:52 | Autoriza en Weppa | — |
| 3:22 | Comprueba que funciona | 2 |

## Pasos

### Capítulo 1 · Copia el prompt

1. **Entra a tu cuenta de Weppa** (0:35). Arriba está el aviso azul «Conecta tu agente a Weppa».
2. **Pulsa Copiar prompt** (0:41). Cuando dice «Copiado», el texto ya está en tu portapapeles.

### Capítulo 2 · Pégalo en tu agente

1. **Abre Claude Desktop y empieza un chat nuevo** (1:01).
2. **Pega el prompt** (1:07): clic derecho → Paste. Es el [prompt 1](prompts.md#prompt-1).
3. **Léelo antes de enviarlo** (1:12). Le dice a Claude dónde está Weppa (un servidor MCP) y que no te pida ninguna clave.
4. **Envíalo** (1:26). Claude responde en dos partes: «Ya quedó» y «Te falta». Sigue sus pasos; a ti te puede responder con otras palabras.

### Capítulo 3 · Autoriza en Weppa

1. **Abre los conectores** (1:58). En esta versión de Claude están en Plugins: botón **+** → **Plugins** → **Add or manage plugins**.
2. **Agrega el conector** (2:10): **Add** → **Add custom connector**.
3. **Llena el formulario** (2:17): en **Server URL**, `https://mcp.weppa.co/mcp` → **Continue**. En **Name**, `weppa` → **Add**. Deja la configuración avanzada vacía: no hace falta ninguna clave.
4. **Revisa en Weppa quién se conecta** (2:33): la aplicación es Claude, la cuenta es la tuya y el permiso.
   - **Operar** deja que tu agente trabaje en tus apps. Lo que borra una app o genera un cobro lo confirmas tú en Weppa.
5. **Autorizar** (2:53).
6. **Conectar y abrir la aplicación de escritorio** (2:58), y acepta que el navegador abra Claude (3:06).
7. **Listo** (3:11): el conector weppa dice **Connected**, con 69 herramientas. La guía de Weppa viene con la conexión: no instalas nada más.

### Capítulo 4 · Comprueba que funciona

1. **Abre un chat nuevo y pregunta** (3:29): «¿Qué apps tengo en Weppa?» ([prompt 2](prompts.md#prompt-2)).
2. **Dale permiso** (3:36): Claude pide **List projects and apps**. Solo mira, no cambia nada. **Allow once** = permitir una vez.
3. **Compáralo con el panel** (3:54): en Weppa → **Tus apps** está la misma app.
4. **Mira la conexión fuera del chat** (4:03): Weppa → **Agente** → **Tokens**. Ahí ves Claude, tu cuenta, el permiso y «conectado». Desde ahí revocas el acceso cuando quieras (4:14).

## Problemas frecuentes

| Qué pasa | Qué haces |
|---|---|
| El agente habla de «Conectores» y no los ves | En Claude Desktop están en **Plugins** (1:58). Si tampoco ves eso, mándale una captura a Claude. |
| Tu cuenta de Claude es de equipo (Team o Enterprise) y no puedes agregar conectores | Solo un Owner los agrega. Pídeselo; después tú autorizas en Weppa. |
| En el chat donde pegaste el prompt Claude no ve las apps | Abre un **chat nuevo**: el de antes no ve el conector recién agregado. |
| Claude te pide una clave | No se la des. La conexión se autoriza en el navegador. |

## Enlaces del video

- Crear la cuenta («el enlace está en la descripción», 0:49): https://visor.weppa.co/signup?utm_source=github&utm_campaign=conecta-agente-claude
- El Lab y los planes («la pasas a Launch», 4:19): https://weppa.ai/es/precios/
- Cómo conectar otros agentes: https://weppa.ai/es/docs/empezar/
