# WhatsApp con IA + Chatwoot y Evolution API

<!-- BORRADOR (2026-12-04). Falta: URL del video, minutos del video final (hoy salen del audio v11r) y el OK del fundador. -->

▶️ **Video:** `<URL del video>` (22 min)

Al terminar tienes un WhatsApp que atiende solo: responde horarios y precios, manda la foto del producto, dice «hoy no hay» si no hay existencias, arma el pedido, crea la cotización en Odoo y le envía el PDF al cliente. Cuando el cliente se queja o pide hablar con una persona, la IA se calla y te asigna la conversación.

El ejemplo es una panadería de prueba. Cámbiala por tu negocio.

**Prompts para copiar:** [prompts.md](prompts.md) · **Hoja de ejemplo:** [hoja-ejemplo/](hoja-ejemplo/)

## Qué necesitas

| | Dónde |
|---|---|
| Un lugar en la nube para las apps. Yo uso Weppa; también sirve tu propio servidor | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=whatsapp-ia-chatwoot-evolution |
| Tu agente conectado a Weppa | https://weppa.ai/es/docs/empezar/ (en el video, minuto 20:29) |
| Un WhatsApp de pruebas: una línea dedicada, no tu número personal | — |
| Una clave de la API de OpenAI (u otro proveedor de IA) | https://platform.openai.com/api-keys |
| Una hoja de Google con tus productos (capítulo 2) | copia [hoja-ejemplo/](hoja-ejemplo/) |

**Probar gratis:** Weppa tiene un modo de prueba (Lab) para probar una app sin tarjeta: https://weppa.ai/es/docs/prueba-en-lab/. Este sistema usa cuatro apps; para dejarlo completo y encendido todo el día, se paga cada app. Precios de hoy: https://weppa.ai/es/precios/

**La API de OpenAI se paga aparte** de la suscripción de ChatGPT. Sin saldo cargado, la clave no funciona.

## Capítulos

| Minuto | Capítulo | Prompts |
|---|---|---|
| 0:00 | El resultado: foto, pedido y PDF por WhatsApp | — |
| 1:39 | Las cuatro piezas: Chatwoot, Evolution API, la automatización y Odoo | — |
| 2:40 | Qué necesitas para seguirme | — |
| 3:22 | **Capítulo 1** · WhatsApp en una bandeja (Chatwoot + Evolution API) | 1 a 5 |
| 10:32 | ¿Me pueden bloquear el número? | — |
| 11:15 | **Capítulo 2** · La IA atiende | 6 y 7 |
| 16:46 | **Capítulo 3** · Por dentro: el panel de Weppa | — |
| 17:34 | **Capítulo 4** · Catálogo, existencias y cotización (Odoo) | 8 a 11 |
| 20:16 | Las cuatro costumbres | — |
| 20:29 | Conecta tu agente | — |
| 21:01 | Cuánto cuesta y cómo empiezas | — |

No lo hagas todo el mismo día. Empieza por el capítulo 1.

## Pasos

### Capítulo 1 · WhatsApp en una bandeja

1. **Comprueba que tu agente ve tu cuenta.** [Prompt 1](prompts.md#prompt-1) (3:44).
2. **Instala Chatwoot**, la bandeja donde tu equipo atiende. [Prompt 2](prompts.md#prompt-2) (3:57). Tu agente te deja un enlace al panel de Weppa: ahí ves el tamaño y el precio, y confirmas tú. La clave inicial de Chatwoot está en el panel, no en el chat.
3. **Instala Evolution API**, el puente con WhatsApp. No está en el catálogo, así que va como app propia. [Prompt 3](prompts.md#prompt-3) (5:55). Fíjate en la fórmula: qué app, para qué, su página oficial, la versión, el nombre y «antes de crearla, dime qué vas a instalar y cuánto cuesta».
4. **Guarda las dos claves** (6:40). Tu agente no te las pide por el chat: te deja un enlace a un formulario privado de Weppa.
   - **Clave del panel de Evolution:** la inventas tú. Que sea larga, con letras y números. Anótala en un lugar seguro: con ella entras al panel de Evolution.
   - **Token de Chatwoot** (8:23): en Chatwoot, tu perfil → Configuración → Token de acceso → copiar.
5. **Conecta Evolution con Chatwoot** y crea la bandeja. [Prompt 4](prompts.md#prompt-4) (8:56).
6. **Escanea el QR** (9:19). Este paso lo haces tú: en el panel de Evolution, abre tu conexión y pide el código QR. En el celular: WhatsApp → Dispositivos vinculados → Vincular un dispositivo.
7. **Prueba:** escribe al número desde otro celular. Si el mensaje no llega a Chatwoot, cuéntaselo a tu agente. [Prompt 5](prompts.md#prompt-5) (9:54).

### ¿Me pueden bloquear el número?

Sí. Evolution API conecta tu WhatsApp como si fuera WhatsApp Web. No es una conexión oficial, y WhatsApp puede bloquear el número de forma temporal o permanente. Usa una línea dedicada, responde (no persigas), sin envíos masivos ni grupos. Para campañas o un número crítico, usa la API oficial de WhatsApp: Chatwoot sigue igual.

### Capítulo 2 · La IA atiende

1. **Crea la clave de OpenAI** (11:41): https://platform.openai.com/api-keys → Create new secret key → ponle nombre y vencimiento → cópiala. Solo se muestra una vez.
2. **Pide la automatización.** [Prompt 6](prompts.md#prompt-6) (11:57). Tiene cuatro partes: qué quieres, con qué información, cuándo la IA no responde y «antes de crearla, dime qué vas a crear y en qué apps». Lee el plan antes de decir que sí.
3. **Guarda las claves** que te pide el agente en el formulario privado (13:54).
4. **Crea la etiqueta «humano» en Chatwoot** (14:42): Ajustes → Etiquetas. Cuando una conversación la tiene, la IA no contesta (14:25).
5. **Pasa los datos a una hoja de Google** (14:52): los precios no van en el prompt. Copia la [hoja de ejemplo](hoja-ejemplo/) con tres pestañas: Productos, Preguntas y No hacer. Publícala (15:13): Archivo → Compartir → Publicar en la web → copia el enlace. Quien tenga el enlace la ve: no pongas datos privados.
6. **Conecta la hoja.** [Prompt 7](prompts.md#prompt-7) (15:28). Desde ahora cambias un precio en la hoja y la IA lo usa, sin tocar la automatización.

Para mejorar cómo responde la IA (13:01): el prompt vive dentro de la automatización, no en el chat. Usa el [prompt de mejora](prompts.md#mejorar-el-prompt-de-la-ia).

### Capítulo 3 · Por dentro

En el panel de Weppa, la app Automatizaciones muestra el historial de cada mensaje: en verde, lo que pasó (17:07). Si un día la IA no responde, mira ahí primero.

### Capítulo 4 · Catálogo, existencias y cotización

1. **Instala Odoo.** [Prompt 8](prompts.md#prompt-8) (17:50).
2. **Configúralo e importa los productos de la hoja.** [Prompt 9](prompts.md#prompt-9) (17:57).
3. **Sube las fotos** (18:19): Ventas → Productos → el producto → clic en la imagen → elige la foto → Guardar.
4. **Conecta la IA con Odoo.** [Prompt 10](prompts.md#prompt-10) (18:32).
5. **Crea la clave de Odoo** (18:43): arriba a la derecha, tu perfil → Preferencias → Seguridad → Nueva clave. Odoo te pide tu contraseña. Guárdala en el enlace que te deja el agente.
6. **Prueba** con un producto sin existencias: la IA dice que hoy no hay (19:08). La primera prueba puede fallar: cuéntaselo al agente (19:23).
7. **El PDF de la cotización por WhatsApp.** [Prompt 11](prompts.md#prompt-11) (19:35).

## Las cuatro costumbres

1. Cuéntale tu negocio, no la técnica.
2. Pídele el plan antes de que haga algo.
3. Si falla, cuéntale lo que viste: una captura, el error y qué esperabas.
4. Los datos, donde tú los cambias (la hoja, Odoo), no en el prompt.

## Problemas frecuentes

| Qué pasa | Qué haces |
|---|---|
| El mensaje llega a Evolution pero no a Chatwoot | [Prompt 5](prompts.md#prompt-5): dile dónde lo viste por última vez. En la grabación pasó y el agente lo corrigió (9:43) |
| La IA no responde | Mira si la conversación tiene la etiqueta «humano». Mira si el asistente está en pausa: panel de Weppa → Automatizaciones → el asistente → Reactivar. Mira el historial (capítulo 3) |
| La clave de OpenAI no funciona | La API se paga aparte de ChatGPT: carga saldo en tu cuenta de OpenAI |
| La IA no lee la hoja | Revisa que esté publicada en la web. En la grabación, el enlace `…/pub?output=csv` redirigía; funcionó la versión `…/pubhtml` del mismo enlace |
| La IA dice un total distinto al de la cotización | Pasó en la grabación (19:23). Pídele que el total lo dé solo el resumen calculado con Odoo y que revise la cotización |
| Me bloquearon el número | Ver «¿Me pueden bloquear el número?». Para volumen, la API oficial de WhatsApp |

## Licencias de las herramientas (leídas el 2026-11-30)

- Chatwoot, edición Community: MIT.
- Evolution API: Apache 2.0 con condiciones (aviso de uso y logo).
- Odoo Community: LGPL v3.

## Enlaces del video

- Evolution API: https://github.com/evolution-foundation/evolution-api
- Claves de OpenAI: https://platform.openai.com/api-keys
- Conectar tu agente a Weppa: https://weppa.ai/es/docs/empezar/
- Prueba una app en Lab: https://weppa.ai/es/docs/prueba-en-lab/
- Conecta tus apps a Automatizaciones: https://weppa.ai/es/docs/conecta-apps-a-automatizaciones/
- Precios de Weppa: https://weppa.ai/es/precios/
- Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=whatsapp-ia-chatwoot-evolution
