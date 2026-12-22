# Prompts · WhatsApp con IA + Chatwoot y Evolution API

Los prompts del video, tal como se escribieron, en orden. Cópialos y cambia lo de tu negocio. Pega uno a la vez y espera a que tu agente termine.

El minuto es el del video. Los nombres `chatwoot-panaderia`, `whatsapp-panaderia` y `odoo-panaderia` son de ejemplo: usa los tuyos.

## Prompt 1

**Comprueba la conexión** · minuto 1:16

```text
Hola. ¿Estás conectado a mi cuenta de Weppa? ¿Qué cuenta es y qué apps tengo?
```

## Prompt 2

**Instala Chatwoot** · minuto 1:29

```text
Tengo una panadería y quiero atender el WhatsApp del negocio desde el computador, con mi equipo. Instálame Chatwoot en Weppa y llámalo chatwoot-panaderia.
```

Tu agente te deja un enlace al panel de Weppa con el tamaño que pide Chatwoot. Ves el precio antes de confirmar. Después de confirmar, escríbele:

```text
Listo, ya la confirmé en el panel. Avísame cuando esté funcionando y dime cómo entro.
```

## Prompt 3

**Instala Evolution API** · minuto 3:27

Desde que se grabó el video, Evolution API entró al catálogo de Weppa como plantilla. Usa este:

```text
Necesito conectar el WhatsApp de la panadería a Chatwoot. Instala Evolution API desde su plantilla del catálogo de Weppa, con su panel visual encendido, y llámala whatsapp-panaderia. Antes de crearla, dime qué vas a instalar y cuánto cuesta.
```

El del video, tal como se escribió:

```text
Necesito conectar el WhatsApp de la panadería a Chatwoot. Para eso se usa Evolution API, que no está en el catálogo de Weppa. Su página es github.com/evolution-foundation/evolution-api. Instálala como app propia, versión 2.3.8, con su panel visual encendido, y llámala whatsapp-panaderia. Antes de crearla, dime qué vas a instalar y cuánto cuesta.
```

Después de crearla en el panel:

```text
Listo, ya la creé en el panel. Instálala.
```

El agente te pide la clave del panel de Evolution: la inventas tú (larga, con letras y números, sin `@ : / %`) y la guardas en el formulario privado de Weppa que te deja. Cuando la guardes:

```text
Ya guardé la clave del panel.
```

## Prompt 4

**Conecta Evolution con Chatwoot** · minuto 6:36

```text
Sí. Entré al panel y funciona. Conecta Evolution con mi Chatwoot. Te dejo el token en el formulario privado de Weppa. Crea la bandeja "WhatsApp Panadería" y avísame cuando esté lista para el QR.
```

Antes, guarda el token de Chatwoot en el formulario privado (en Chatwoot: tu perfil → Configuración → Token de acceso). Después, escanea el QR con el celular (6:59).

## Prompt 5

**Si el mensaje no llega a Chatwoot** · minuto 7:34

```text
Ya escaneé el QR y el WhatsApp quedó conectado. Un cliente escribió "Hola, ¿tienen pan de bono hoy?" y el mensaje llegó a Evolution, pero no aparece en Chatwoot. Revisa qué pasa y arréglalo.
```

Cámbialo por lo que tú viste. La idea: dónde viste el mensaje por última vez, qué esperabas y qué pasó.

## Prompt 6

**La IA atiende el WhatsApp** · minuto 9:37

```text
Quiero que una IA atienda el WhatsApp de la panadería desde Chatwoot. Que responda preguntas de horarios, productos y pedidos con esta información: Panadería La Esquina abre de lunes a sábado de 6 a. m. a 8 p. m. y domingos de 7 a. m. a 1 p. m. Pan de bono $1.500, almojábana $1.500, pandebono relleno $2.500, buñuelo $1.200, croissant $3.500 y torta de chocolate por porción $6.000. El pan de bono sale caliente a las 7 a. m. y a las 4 p. m. Se aparta pedido hasta por 2 horas. Si el cliente se queja, pide más de 50 unidades o quiere hablar con una persona, que no responda: etiqueta la conversación como humano y asígnamela. Usa la API de OpenAI con mi clave, que te dejo en el formulario privado de Weppa. Antes de crearla, dime qué vas a crear y en qué apps.
```

Cambia los datos por los de tu negocio. Cuando el agente te muestre el plan, léelo y responde:

```text
Sí, sigue. Los pedidos los confirma la IA y deja una nota interna para el equipo.
```

Después guarda las dos claves (OpenAI y Chatwoot) en los formularios privados que te deja el agente.

### Mejorar el prompt de la IA

**Minuto 10:41.** El prompt queda guardado dentro de la automatización. Para cambiar cómo responde:

```text
Muéstrame el prompt actual del asistente de WhatsApp y mejóralo para que <lo que quieres que cambie>. Antes de cambiarlo, dime qué vas a modificar.
```

## Prompt 7

**La IA lee la hoja de Google** · minuto 13:11

```text
Ahora quiero que el asistente consulte los productos, las preguntas frecuentes y lo que no debe hacer en esta hoja de Google, en vez del texto que te di. Tiene tres pestañas: Productos, Preguntas y No hacer. La publiqué en la web: [enlace de tu hoja]. Si cambio un precio en la hoja, el asistente debe usar el precio nuevo sin que yo te avise. Antes de cambiarlo, dime qué vas a hacer.
```

Pega el enlace de tu hoja publicada en lugar de `[enlace de tu hoja]`. Si el agente tiene problemas para leerla:

```text
Sí, sigue. Para evitar la redirección, usa la versión HTML publicada del mismo enlace (cambia /pub?output=csv por /pubhtml).
```

## Prompt 8

**Instala Odoo** · minuto 15:33

```text
Quiero llevar el catálogo y los pedidos de la panadería a Odoo. Instala Odoo 20 desde el catálogo de Weppa y llámalo odoo-panaderia. Antes de crearlo, dime qué vas a instalar y cuánto cuesta.
```

## Prompt 9

**Configura Odoo e importa los productos** · minuto 15:40

```text
Listo, ya lo creé. Configúralo así: empresa Panadería La Esquina, Colombia, pesos colombianos, idioma español e IVA del 19 % incluido en el precio. Activa Ventas e Inventario. Después importa los productos de la pestaña Productos de mi hoja de Google, con su precio y una categoría (Panadería o Pastelería): [enlace de tu hoja]. Ponles 30 unidades en existencia, menos la torta de chocolate, que va en 0. Las fotos las subo yo.
```

Cambia la empresa, el país, la moneda y el impuesto por los tuyos.

## Prompt 10

**La IA trabaja sobre Odoo** · minuto 16:15

```text
Ya subí las fotos. Ahora conecta el asistente de WhatsApp de la panadería con este Odoo. Que los productos, precios, existencias y fotos los lea de Odoo y no de la pestaña Productos de la hoja; las preguntas y lo que no debe hacer siguen en la hoja. Si un producto tiene 0 existencias, que diga que hoy no hay. Si el cliente pide ver un producto, que le mande la foto por WhatsApp. Cuando el cliente confirme un pedido, que cree una cotización en Odoo con su nombre y su número, y deje una nota en Chatwoot con el número de la cotización. El asistente está en pausa: déjalo así hasta que yo lo pruebe. Antes de cambiarlo, dime qué vas a hacer.
```

Cuando el agente te pida la clave de Odoo, créala (tu perfil → Preferencias → Seguridad → Nueva clave) y guárdala en el formulario privado. Para probar, enciende el asistente: panel de Weppa → Automatizaciones → el asistente → Reactivar.

### Si la prueba sale mal

**Minuto 17:06.** En la grabación, la IA dijo un total distinto al de la cotización. El mensaje fue parecido a este:

```text
Probé por WhatsApp con 4 pandebonos y 2 croissants. El resumen sale bien, pero antes el asistente escribe otro total, y son distintos. Arréglalo para que el total lo diga solo el resumen calculado con Odoo, y revisa que la cotización haya quedado bien.
```

## Prompt 11

**Envía el PDF de la cotización** · minuto 17:18

```text
Cuando el cliente confirme el pedido y crees la cotización en Odoo, envíale por WhatsApp el PDF de esa cotización, el mismo que genera Odoo. Después del PDF, una sola línea: "Te envío tu cotización. Te la guardamos hasta las 6 p. m.". Si el PDF no se puede generar, no inventes nada: deja la nota interna en Chatwoot y asígname la conversación. Antes de cambiarlo, dime qué vas a modificar y cómo lo vas a probar.
```
