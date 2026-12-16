# Facturación electrónica DIAN en Odoo 20 Community, con tu agente de IA

▶️ **Video:** https://youtu.be/tVK_PrtQa34 (22:18 min)

Al terminar tienes un Odoo 20 Community en la nube, con el módulo de la DIAN instalado por tu agente, y una factura de prueba aceptada, con su CUFE y su código QR. Todo es en modo **Demostración**: no se envía nada a la DIAN. No uses tu NIT real ni tu certificado. [Qué falta para facturar de verdad](#qué-falta-para-facturar-de-verdad).

El ejemplo es una ferretería inventada. Los datos están abajo, para copiar.

**Prompts para copiar:** [prompts.md](prompts.md) · **Módulo para Odoo 20:** [modulo/](modulo/) · **Qué cambió en el port:** [modulo/CAMBIOS.md](modulo/CAMBIOS.md)

## Qué necesitas

| | Dónde |
|---|---|
| Un lugar en la nube para Odoo. Aquí es un **Lab**, el espacio gratis de Weppa para probar, sin tarjeta | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-dian-odoo20-community |
| Un agente de IA conectado a Weppa. El recorrido se probó con la app de escritorio de Codex, cuya ventana se titula «ChatGPT» | Parte 2 de esta guía. Otros agentes: https://weppa.ai/es/docs/empezar/ |

Precios de hoy: https://weppa.ai/es/precios/

## Capítulos

| Minuto | Capítulo | Prompts |
|---|---|---|
| 0:00 | La factura de prueba, aceptada | — |
| 0:29 | Lo que vas a tener | — |
| 1:29 | Tu agente conectado a tu servidor | — |
| 2:15 | Instalar Odoo 20 Community en un Lab | 1 y 2 |
| 4:05 | Entrar a Odoo | — |
| 4:42 | Portar un módulo de Odoo 19 a Odoo 20 | 3 |
| 8:27 | Instalar el módulo DIAN de Colombia | 4 |
| 9:52 | Configurar la empresa | — |
| 11:51 | Plan de cuentas de Colombia e IVA 19 % | — |
| 12:34 | Numeración DIAN en modo Demostración | — |
| 14:18 | Crear el cliente y el producto | — |
| 16:14 | Emitir la factura electrónica con CUFE | — |
| 17:32 | Revisar el PDF y el código QR | — |
| 18:18 | Pausar el Lab | 5 |
| 18:57 | Conectar Codex a Weppa por MCP | — |
| 20:36 | Qué falta para facturar de verdad | — |
| 20:51 | Elegir y cargar el certificado de firma digital en Odoo | — |

El video conecta el agente al final, para quien todavía no lo tiene. Esta guía lo pone al principio: sigue las partes en orden.

## Datos de prueba (inventados; cópialos tal cual)

| Campo | Valor |
|---|---|
| Empresa | `Ferretería La Esquina Demo SAS` |
| NIT de la empresa | `900999111-1` |
| Dirección de la empresa | `Calle 10 # 20-30`, ciudad `Bogotá`, estado «Bogotá (CO)», código postal `110111`, país Colombia |
| Régimen de empresa y cliente | «Impuesto sobre las ventas – IVA» |
| Responsabilidad de empresa y cliente | escribe `R-99` → «R-99-PN No aplica – Otros *» |
| Actividad económica de la empresa | `4752` |
| Cliente | `Constructora Prueba Andina SAS` |
| NIT del cliente | `901999222-4` |
| Dirección del cliente | `Carrera 43A # 1-50`, ciudad «MEDELLÍN (05001)», país Colombia |
| Actividad económica del cliente | `4111` |
| Producto | `Caja de tornillos de prueba x100`, precio `45000`, IVA 19 % |
| Producto UNSPSC y Referencia | «Tornillos para drywall» (escribe `tornillos`) y `TOR-100` |
| Cantidad y total esperado | 2: base 90.000 + IVA 17.100 = **107.100** |

### Numeración de prueba

| Campo en Odoo | Valor |
|---|---|
| Identificación | `11111111-2222-3333-4444-555555555555` |
| Pin | `12345` |
| Tipo de Resolución (Habilitación) | «FACTURA ELECTRÓNICA DE VENTA» (viene puesto) |
| Resolución (Hab.) | `18760000001` |
| Prefijo (Hab.) | `FEDM` |
| Número de Inicio (Hab.) / Número de Fin (Hab.) | `1` / `1000` |
| Clave Técnica (Hab.) | `a1b2c3d4e5f60718293a4b5c6d7e8f9012345678` |
| Fecha Inicio Resolución (Hab.) | `01/01/2026` |
| Fecha Fin Resolución (Hab.) | `31/12/2027` |
| Caja de texto debajo | `Resolución DIAN de prueba 18760000001, prefijo FEDM, rango 1 a 1000 (demostración)` |
| TestSetId (Hab.) | vacío |

## Parte 1. Crea tu cuenta de Weppa

Si ya tienes cuenta, entra en https://visor.weppa.co y pasa a la Parte 2.

1. Abre https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-dian-odoo20-community.
2. Elige **una** de las dos formas:
   - **Google:** pulsa «Continuar con Google» y elige tu correo. Al continuar aceptas los términos y la privacidad; no hay formulario aparte: Weppa toma el nombre de tu cuenta de Google.
   - **Correo:** llena «Nombre de tu cuenta» (tu empresa o tu proyecto), «Tu nombre», «Correo» y «Contraseña» (entre 8 y 128 caracteres).
3. Solo con correo: marca «Acepto los términos, la política de privacidad y la política de uso», completa la verificación de humano y pulsa «Crear cuenta». En «Verifica tu correo», escribe el código que te llega.

**Quedó bien**: entras al visor con tu cuenta.
**Si falla:** si ya tenías cuenta, usa «Entra», al pie del formulario. Si el código no llega, mira el correo no deseado o pide otro.

## Parte 2. Conecta Codex a Weppa

*Minuto 18:57 del video*

1. En Codex, pulsa tu avatar (abajo a la izquierda) → «Ajustes».
2. En la lista de la izquierda, baja a «Integraciones» → «Complementos» → pestaña «MCP».
3. Pulsa «Añadir» → «Añadir servidor MCP». Se abre «Conectar a un MCP personalizado».
4. Nombre: `weppa`. Tipo: «HTTP con transmisión en tiempo real» (viene «STDIO»; cámbialo). URL: `https://mcp.weppa.co/mcp`. Deja vacío lo demás y pulsa «Guardar».
5. Junto a `weppa`, pulsa «Autenticar». Se abre el navegador con «Codex quiere conectarse a Weppa». Comprueba que la cuenta sea la tuya.
   - Si en vez de eso sale «Entra para conectar …», el navegador no tiene tu sesión: entra con el mismo método con el que creaste la cuenta (Google o correo) y volverás a la autorización.
   - Si aparece otra cuenta: pulsa «Cancelar», cierra sesión en https://visor.weppa.co, entra con la tuya y pulsa «Autenticar» otra vez.
6. Deja «Operar» (viene marcado; la otra opción es «Solo mirar») y pulsa «Autorizar». Verás «Authentication complete. You may close this window.» Cierra la pestaña.
7. Vuelve a Codex → «Complementos» → «MCP».

**Quedó bien:** `weppa` muestra sus herramientas (eran 69; el número puede cambiar) y ya no tiene el botón «Autenticar».

**Si falla:** si sigue «Herramientas no disponibles» con «Autenticar», pulsa «Autenticar» otra vez y completa «Autorizar».

## Parte 3. Crea tu Odoo 20 en un Lab

*Minuto 2:15 del video*

**Antes de empezar, ten presente:**

- Cada encendido del Lab dura hasta 2 horas y luego se apaga solo. Hay 10 horas al mes. En la prueba, unos 15 minutos encendido descontaron 1 hora: haz las Partes 3 a 10 de corrido.
- Tienes 3 espacios de Lab.
- El Lab no tiene copia diaria y se elimina tras 14 días sin uso, con aviso previo. Usa solo datos de prueba.
- El visor no muestra cuántas horas ni espacios te quedan. Pregúntaselo a Codex.

1. En un chat nuevo de Codex («Nuevo chat»; si tu Codex está en inglés, «New chat»), pregunta:

➡️ [Prompt 1](prompts.md#prompt-1)

   Sigue si tienes al menos un espacio libre y 2 horas.

2. En otro chat nuevo, cambia `TUNOMBRE` por algo tuyo (minúsculas, sin espacios) y envía:

➡️ [Prompt 2](prompts.md#prompt-2)

Este mensaje crea una sola app de Lab. Espera unos 3 minutos.

En adelante, **TU-APP** es ese nombre completo (por ejemplo, `odoo-dian-ana`).

**Quedó bien:** Codex responde que está funcionando y te da el acceso a tu Odoo: la dirección `https://TU-APP.weppa.co/web/login` o un enlace como «Abrir Odoo». En el visor, la app puede aparecer como «Pro»: es normal en un Lab.

**Si falla:**
- Si Codex pide permiso para crear el Lab, autoriza solo eso: «Autorizo crear ese Lab gratis. No crees apps de pago.»
- Responde «Lab no está disponible para esta cuenta»: repetir el pedido no lo cambia. Comprueba que Codex esté conectado a tu cuenta (Parte 2). Si es la tuya, escribe a soporte@weppa.ai.
- No quedan espacios u horas: no sigas en este Lab. Espera a que se renueve el cupo, o crea una app que se queda encendida: los planes están en https://weppa.ai/es/precios/.

## Parte 4. Entra a Odoo y ponlo en español

*Minuto 4:05 del video*

Hazlo **antes** de instalar el módulo y de configurar la empresa.

1. Abre la ficha de tu app en `https://visor.weppa.co/ns/TU-APP` (con el nombre de tu app en lugar de `TU-APP`). En el visor, tu Lab también sale en «Apps», en la lista «Tus apps», con la etiqueta «Lab». En la ficha, pestaña «Resumen», baja hasta la tarjeta «Accesos», debajo del cuadro «Lab · encendida» (no pulses «Pasar a producción»): ahí están el «Usuario administrador» (es el correo de tu cuenta) y la «Clave inicial». Pulsa «Copiar» junto a la clave; no hace falta «Revelar». La pestaña «Claves» sale vacía: ahí no está. No pegues la clave en el chat.
2. Abre la dirección de la app en una pestaña nueva. En «Email» pon el usuario administrador, en «Password» pega la clave y pulsa Enter.
3. Pulsa el menú de apps (la cuadrícula, arriba a la izquierda) → «Settings».
4. En el buscador, escribe `Languages` y pulsa «Add Languages».
5. Elige «Spanish (CO) / Español (CO)» y pulsa «Add».
6. Pulsa «Switch to Spanish (CO) / Español (CO) & Close».

**Quedó bien:** Ajustes se ve en español y dice «2 Idiomas».
**Si falla el ingreso:** vuelve a copiar la clave desde la ficha; no la escribas a mano.

## Parte 5. Pide a tu agente que instale el módulo

*Minuto 8:27 del video*

En un chat nuevo de Codex, cambia `TU-APP` por el nombre de tu Lab y envía:

➡️ [Prompt 4](prompts.md#prompt-4)

Tarda entre 5 y 10 minutos.

**Lo normal en un Lab:** Codex dice que Weppa rechazó la copia de seguridad porque los Labs gratuitos no la admiten, y sigue. No tienes que aprobar nada.

**Si aun así Codex pide permiso** para algo que está en el mensaje (dependencias, catálogos, la secuencia, el formato de envío o el contacto «Consumidor Final»), responde:

➡️ [Prompt 4b](prompts.md#prompt-4b)

No aceptes borrar, pagar ni tocar otra app.

**Quedó bien:**
1. Codex responde que los dos módulos están «Instalado».
2. En Odoo, pulsa F5 → menú de apps → «Aplicaciones». En el buscador escribe `Colombia` y pulsa Enter. Al pulsar Enter aparece sola la etiqueta «Módulo Colombia», junto al filtro «Aplicaciones» que ya estaba; no tienes que elegirla en ninguna lista. Saldrá «No se encontró ningún módulo»: quita el filtro «Aplicaciones» (la x de esa etiqueta en la barra) y deja «Módulo Colombia».
3. Ves 4 resultados. «Colombia - Pre-configuración Factura Electrónica» y «Colombia - Factura Electrónica Software Propio» tienen «Más información», sin botón «Activar»: son los dos que instalaste. «Colombia - Accounting» también dice «Más información». «Colombian - Point of Sale» sí dice «Activar»: no lo toques.

**Si falla:**
- Sin el filtro «Aplicaciones» tampoco aparecen: pídele a Codex que relea en Odoo si los dos módulos quedaron instalados y te diga qué falló.
- El agente responde sin usar herramientas de Weppa: revisa la Parte 2 y abre un chat nuevo.

## Parte 6. Configura la empresa

*Minuto 9:52 del video*

1. Menú de apps → «Ajustes». En el buscador escribe `Empresas` y pulsa «Actualizar información». La pestaña «Información Fiscal» todavía no aparece: sale cuando «País» es Colombia.
2. Pestaña «Información general». Escribe el nombre arriba, en «Nombre de la empresa», y llena «Dirección» así:
   - Primera línea («Calle...»): `Calle 10 # 20-30`. «Calle 2» queda vacía.
   - «País»: `Colombia`. Ponlo antes del estado.
   - «Ciudad»: texto libre, escribe `Bogotá`.
   - «Estado»: escribe `Bogot` y elige «Bogotá (CO)».
   - «C.P.»: `110111`.

   En «TIN» pon `900999111-1` (es el NIT; el campo puede seguir llamándose «TIN» después de guardar). La «Moneda» debe decir COP.
3. Pestaña «Información Fiscal»: en «Regimen Fiscal» y «Responsabilidades» pon los valores de la tabla. En «Principal actividad economica», escribe `4752` y elige «4752 - Comercio al por menor de artículos de ferretería…».
4. Guarda con el icono de nube.

**Quedó bien:** arriba dice «Ferretería La Esquina Demo SAS».

**Si falla** y no ves la pestaña «Información Fiscal»: en «Información general», pon «País» = `Colombia`.

**Si falla** y sale «¡Vaya! Ocurrió un error» con `"res.company"."l10n_co_regimen_fiscal" field is undefined`, envía a Codex esto y luego pulsa F5:

➡️ [Prompt 4c](prompts.md#prompt-4c)

### Pon la razón social en el PDF

5. Menú de apps → «Ajustes». En el buscador escribe `Empresas`. Dentro de la sección «Empresas», debajo de «Diseño del documento», pulsa «Configurar diseño del documento».
6. En el campo «Dirección», pulsa Ctrl+Inicio (en Mac, haz clic antes de la primera letra), escribe `Ferretería La Esquina Demo SAS` y pulsa Enter.
7. Haz clic en una zona vacía de la ventana, fuera del campo, y espera unos segundos. La vista previa de la derecha muestra ahora la razón social como primera línea (antes del clic no cambia).
8. Pulsa «Siguiente». Eso guarda el diseño y cierra la ventana; no hay otro botón que pulsar.

**Quedó bien:** viste la razón social en la vista previa y la ventana se cerró. «Your logo» es el espacio del logo vacío: es normal en esta prueba.

### Plan de cuentas de Colombia

*Minuto 11:51 del video*

9. Menú de apps → «Facturación» → «Configuración» → «Ajustes». En el buscador escribe `Localización`. Si al entrar en Facturación sale un recorrido guiado, pulsa «Detener recorrido».
10. En «Localización fiscal», abre la lista que dice «Plan de cuentas genérico (el mínimo necesario)», elige «🇨🇴 Colombia» y pulsa «Guardar» (tarda unos 15 s).

**Quedó bien:** en la misma pantalla de ajustes, debajo de «Localización fiscal», en «Impuestos» → «Impuestos predeterminados», «Impuesto de venta» dice «19% IVA». Si no ves ese bloque, borra lo escrito en el buscador.
**Si falla** y «Impuesto de venta» sigue en 15 % (o en «Facturación» → «Configuración» → «Impuestos» solo ves impuestos de 15 % y 0 %): confirma que el país de la empresa es Colombia y repite los pasos 9 y 10.

## Parte 7. Configura la numeración

*Minuto 12:34 del video*

1. «Facturación» → «Configuración» → «Diarios» y abre «Ventas» (en la lista, columna «Nombre del diario»). Si no hay uno con ese nombre, abre el que diga «Ventas» en la columna «Tipo».
2. Marca «Usa Documentos?». Aparece la pestaña «DIAN - Modo de Operación».
3. En esa pestaña, deja el modo «Demostración» (viene así). Llena «Identificación», «Pin» y el «Rango de numeración (Habilitación)» con la tabla de numeración de prueba. El bloque y sus campos dicen «Habilitación» o «(Hab.)» aunque el modo sea «Demostración»: es correcto, llénalos ahí. Si un campo ya trae un número (por ejemplo, ceros), bórralo y escribe el de la tabla.
4. Guarda con el icono de nube y pulsa F5.
5. Pestaña «Ajustes avanzados» → «Intercambio de datos electrónicos»: marca «Facturación electrónica: DIAN Colombia - Factura Electrónica (Software Propio)» y guarda. **Sin esta casilla la factura no se envía.**

**Quedó bien:** en «DIAN - Modo de Operación» se lee «No se envía nada a la DIAN. Las respuestas se simulan localmente.», los valores siguen ahí (la fecha inicial se ve como «1 de ene») y la casilla está marcada.
**Si falla** y no aparece la casilla: confirma que guardaste con «Usa Documentos?» marcado y pulsa F5.

## Parte 8. Crea el cliente y el producto

*Minuto 14:18 del video*

### Cliente

1. «Facturación» → «Clientes» → «Clientes» → «Nuevo».
2. Arriba, en «Nombre (empresa o persona)», escribe el nombre. No hay que elegir entre empresa y persona. En «Dirección» pon la calle, el país «Colombia» y, en «Ciudad», escribe `MEDELL` y elige «MEDELLÍN (05001)» de la lista: el estado y el código postal se llenan solos.
3. Debajo de la dirección, en «NIT», escribe el número; no hay que elegir tipo de identificación. En la columna derecha, arriba de las pestañas, cambia «Idioma» a «Spanish (CO) / Español (CO)». Viene en inglés y así el PDF saldría con encabezados en inglés.
4. Pestaña «Ventas y compras», baja hasta el bloque «Información fiscal» y llena:
   - «Regimen Fiscal»: «Impuesto sobre las ventas – IVA».
   - «Responsabilidades»: escribe `R-99` y elige «R-99-PN No aplica – Otros *».
   - «Principal actividad economica»: escribe `4111` y elige «4111 - Construcción de edificios residenciales».
5. Guarda con la nube.

**Quedó bien:** guarda sin avisos.
**Si falla** con «Faltan algunos campos obligatorios»: los datos fiscales están en «Ventas y compras», no en «Facturación».

### Producto

6. «Facturación» → «Clientes» → «Productos» → «Nuevo».
7. Pon el nombre y en «Precio de venta» `45000`. «19% IVA» viene puesto y el tipo es «Bienes».
8. Quédate en la pestaña «Información general» y baja un poco. A la izquierda, en «Producto UNSPSC», escribe `tornillos` y elige «Tornillos para drywall» (en la prueba era la segunda opción). A la derecha, en «Referencia», escribe `TOR-100`.
9. Guarda con la nube.

**Quedó bien:** el título dice «[TOR-100] Caja de tornillos de prueba x100».
**Si falla** la búsqueda de UNSPSC, o la de actividad `4752` muestra todos los códigos, o `R-99` da error: tienes otra versión del módulo. Tiene que ser la del commit `7dd73bee`.

## Parte 9. Emite la factura

*Minuto 16:14 del video*

1. «Facturación» → «Clientes» → «Facturas» → «Nuevo».
2. En «Cliente», escribe `Constructora` y elígelo.
3. En «Líneas de factura», pulsa «Agregar una línea», elige el producto escribiendo `tornillos` y pon cantidad `2`.
4. Revisa: subtotal 90.000, IVA 17.100 y total **107.100**. «Forma de Pago», «Medio de Pago» y «Tipo de Documento» se llenan solos.
5. Guarda con la nube y pulsa «Confirmar».
6. Arriba sale un aviso azul: «La factura se enviará pronto a DIAN Colombia - Factura Electrónica (Software Propio)». A su derecha, pulsa «Procesar ahora» y espera unos 8 segundos. Antes de pulsarlo, «Facturación electrónica» dice «Por enviar»; al terminar, el aviso desaparece, dice «Enviado» y debajo del cliente salen «Estado en DIAN» y «Estado RADIAN».
7. Baja al historial de mensajes y lee el mensaje de OdooBot.

**Quedó bien:**
- El número es `FEDM1` y el estado, «Registrado».
- «Estado en DIAN: **Aceptado**» y «Facturación electrónica: Enviado». «Estado RADIAN: Pendiente» es normal aquí.
- El mensaje dice «[DEMO] Documento validado (simulación)» y trae el CUFE.

**Si falla:**
- Se pierde lo que escribiste en la línea (el formulario se mueve al guardarse solo): pulsa otra vez «Agregar una línea».
- No aparece «Procesar ahora» o el estado no cambia: revisa el paso 5 de la Parte 7.

## Parte 10. Revisa el PDF y el código QR

*Minuto 17:32 del video*

1. En la factura, pulsa «Imprimir». Se descarga `FEDM1.pdf`.
2. Ábrelo desde las descargas.

**Quedó bien:** arriba están la razón social, el NIT, el régimen y la responsabilidad; el título es «Factura Electrónica de Venta FEDM1»; abajo hay un QR, el CUFE y la resolución. Donde va el logo dice «Your logo»: es normal, porque no subiste uno.

**Si falla:**
- Salen «Invoice Date», «Due Date» o «Description»: en el cliente pon «Idioma» = «Spanish (CO)», guarda e imprime otra vez.
- No sale la razón social: haz los pasos 5 a 8 de la Parte 6 e imprime otra vez.

El «Aceptado» es una **simulación**. El CUFE lo calcula el módulo, pero la factura no queda registrada en la DIAN.

## Al terminar: pausa tu Lab

*Minuto 18:18 del video*

1. En el visor, abre tu Lab → pestaña «Ajustes».
2. Baja hasta el botón «Pausar TU-APP», púlsalo y confirma en la ventana que se abre. Si esa ventana habla de copias diarias, no cuentes con ellas: un Lab no tiene copia diaria.

**Quedó bien:** arriba dice «Pausada · No responde; sus datos siguen guardados». No pulses «Eliminar».

**Para volver:** en Codex, envía `Enciende mi Lab de Odoo` ([Prompt 5](prompts.md#prompt-5)). En la prueba tardó unos 40 segundos y respondió a qué hora se apaga. Si el Lab se apagó solo a mitad del recorrido, haz lo mismo y sigue donde ibas.

## Qué es cada cosa

| Término | Qué es |
|---|---|
| Community | La versión gratuita y de código abierto de Odoo. |
| Enterprise | La versión de pago de Odoo. Trae su propio módulo para la DIAN; el de esta guía no se probó ahí. |
| Módulo | Paquete que agrega funciones a Odoo. |
| OCA | La asociación de la comunidad de Odoo que publica módulos abiertos. |
| Agente y MCP | El asistente de IA (aquí, Codex) y la conexión con la que usa las herramientas de Weppa. |
| Lab | Espacio gratis de Weppa para probar una app. No tiene copia diaria y se apaga solo: no guardes ahí datos reales. |
| Modo Demostración | Simula la respuesta de la DIAN sin enviar nada. |
| CUFE | Código único que identifica una factura electrónica. |
| Resolución de numeración | Autorización de la DIAN para facturar con un prefijo y un rango. |

## Cómo se portó el módulo de Odoo 19 a Odoo 20

*Minuto 4:42 del video*

No tienes que hacer esto: tú instalas el módulo listo. Te compartimos la versión que hicimos.

**Portar** es adaptar un módulo hecho para una versión de Odoo para que funcione en otra.

**Cómo se hizo:** se partió de [OCA/l10n-colombia](https://github.com/OCA/l10n-colombia/tree/00cf6ed1), rama 19.0, commit `00cf6ed1`. Un agente lo adaptó a Odoo 20 y se probó en un Odoo 20 limpio en modo Demostración. Después se corrigieron tres fallos que no se notaban al instalar: el CUFE de Demostración, el envío a la DIAN que salía vacío y las búsquedas.

| Qué cambió | En 19 | En 20 |
|---|---|---|
| Permisos | `ir.model.access.csv`, una columna por permiso | `security/ir.access.csv`, una columna `operation` |
| Numeración por tipo de documento | `_get_last_sequence_domain` trabajaba con texto y parámetros | devuelve un objeto `SQL` |
| Sobre que se envía a la DIAN | `t-raw`, que en 20 deja el cuerpo vacío | `t-out`, con el cuerpo como `Markup` (`templates/soap_envelope.xml`) |
| Búsqueda al escribir actividades | `_name_search` | `_rec_names_search` |

La idea que debes llevarte: **que instale no basta; hay que probar cada pantalla.**

Prompt para intentarlo con otro módulo:

➡️ [Prompt 3](prompts.md#prompt-3)

Si aun así el agente pide permiso para algo de eso, responde:

➡️ [Prompt 3b](prompts.md#prompt-3b)

El detalle completo está en [modulo/CAMBIOS.md](modulo/CAMBIOS.md). Si quieres aprender más sobre importar módulos, escríbelo en los comentarios del video.

## Qué falta para facturar de verdad

*Minuto 20:36 del video*

**¿Y el certificado?** En modo Demostración no necesitas el tuyo. El módulo trae uno de prueba, firma con él y no envía nada a la DIAN. Esa factura no tiene validez.

Para facturar de verdad te falta esto, en este orden:

| # | Qué falta | Dónde se hace |
|---|---|---|
| 1 | **Registrarte** como facturador y elegir el modo «Software propio». Ahí defines el Pin del software y el portal te da su ID | [Portal de habilitación](https://catalogo-vpfe-hab.dian.gov.co/User/Login) |
| 2 | **Tu certificado de firma digital**, de una entidad acreditada por la ONAC. El gratuito de la DIAN no sirve aquí: solo funciona en su solución gratuita | [Directorio de la ONAC](https://onac.org.co/directorio-de-acreditados/) |
| 3 | **Cargar el certificado y su clave privada** en Odoo, tú mismo. Nunca los pegues en el chat de tu agente | Odoo: «Ajustes» → «Certificados» |
| 4 | **Pasar el set de pruebas** de la DIAN: 8 facturas, 1 nota débito y 1 nota crédito, firmadas con tu certificado. Confirma la cantidad en tu portal: las páginas de la DIAN no la muestran todas igual | Odoo, en modo «Habilitación» |
| 5 | **Registrar la fecha de inicio** de operación. Ese día el RUT se actualiza solo con la responsabilidad 52 | Portal de habilitación |
| 6 | **Pedir tu numeración real** y asociar el prefijo a tu software | MUISCA y portal de la DIAN |
| 7 | **Cambiar el diario** a modo «Producción», con esa numeración | Odoo, pestaña «DIAN - Modo de Operación» |

### El certificado: de la entidad a tu Odoo

*Minuto 20:51 del video*

**Con la entidad**

1. Abre el [directorio de la ONAC](https://onac.org.co/directorio-de-acreditados/) y filtra por «ECD», Entidades de Certificación Digital.
2. Pide a una de ellas un certificado de firma digital para **facturación electrónica de la DIAN con software propio**, a nombre de tu empresa y con su NIT.
3. Antes de pagar, confirma dos cosas: que te entregan un **archivo** con su clave privada (`.p12` o `.pfx`, o `.pem` con la clave aparte) y cuánto dura. Si solo lo entregan en un token físico o en la nube, este módulo no lo puede usar: firma con la clave guardada en Odoo.
4. Guarda el archivo y su contraseña en un lugar seguro.

**En Odoo**, en tu instalación definitiva y no en el Lab:

1. Abre el menú de aplicaciones, arriba a la izquierda, y entra a «Ajustes».
2. En «Buscar…» escribe `Certificados`. En el bloque «Certificados y claves», pulsa «Certificados».
3. Pulsa «Nuevo». Escribe un «Nombre» que reconozcas.
4. En «Certificado», pulsa «Sube tu archivo» y elige tu `.p12` o `.pfx`.
5. Escribe la «Contraseña del certificado».
6. Pulsa el icono de la nube, «Guardar de forma manual».

**Quedó bien cuando** ves tres datos que Odoo llena solo:

- «Nombre del asunto», con el nombre de tu empresa.
- «Validez», con la fecha de inicio y la de fin. Es normal que el inicio salga en rojo si ya pasó.
- «Clave privada», con un archivo terminado en `.key`. «Clave pública» puede quedar vacía.

En la lista «Certificados», la casilla «Validez» sale marcada.

**Si falla** con «No fue posible cargar este certificado. Es probable que el contenido o la contraseña sean incorrectos»: revisa la contraseña y el archivo. Odoo no guarda nada hasta que coincidan.

**Si te dieron un `.pem` con la clave en otro archivo:**

1. Sube el `.pem` en «Certificados» y guarda. «Clave privada» queda vacía.
2. Vuelve a «Ajustes», entra a «Claves» y pulsa «Nuevo». Borra el nombre «New key» y escribe el tuyo. Sube la clave en «Archivo de clave», escribe su contraseña si tiene y guarda.
3. Abre otra vez el certificado, elige esa clave en «Clave privada» y guarda.

**Dónde se cambia el modo:** «Facturación» → «Configuración» → «Diarios» → «Ventas» → pestaña «DIAN - Modo de Operación». Ahí están «Demostración», «Habilitación» y «Producción». En Demostración el módulo firma con su certificado de prueba, no con el tuyo. No cambies el modo hasta terminar tu registro en la DIAN.

Según el código del módulo, en «Habilitación» y «Producción» busca solo un certificado vigente de esa empresa. Si no lo encuentra, dice «No se encontró certificado válido para firmar el XML».

La carga la hicimos en Odoo 20 el 2026-12-15 con un certificado **inventado**, `.p12` y `.pem`. No la hicimos con uno real, ni firmamos con él ante la DIAN.

**Este módulo no se ha probado en los modos Habilitación ni Producción.** Los pasos ante la DIAN salen de sus páginas oficiales; no los hicimos. Antes de empezar, revísalos con tu contador.

Fuentes, leídas el 2026-12-15: [requisitos para ser facturador electrónico](https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/requerimientos-para-ser-facturador-electronico/), [registro y set de pruebas](https://www.dian.gov.co/impuestos/factura-electronica/Documents/Registro_y_seleccion_modo_de_operacion_Facturacion_Electronica_DIAN.pdf#page=10) y [certificado gratuito](https://www.dian.gov.co/impuestos/factura-electronica/Documents/Capacitacion_solicitud_certificados_digitales.pdf#page=11).

## Enlaces del video

- Módulo DIAN para Odoo 20, en la versión exacta del video: https://github.com/weppa-cloud/tutoriales/tree/7dd73bee62510dba3aa16fbe674a21c9e3cac934/facturacion-dian-odoo20-community/modulo
- Módulo original de la OCA, para Odoo 19: https://github.com/OCA/l10n-colombia/tree/00cf6ed1
- Propuesta a la OCA para Odoo 20: https://github.com/OCA/l10n-colombia/pull/33
- Qué es el Lab: https://weppa.ai/es/docs/prueba-en-lab/
- DIAN, factura electrónica: https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/factura-electronica/
- DIAN, portal de habilitación: https://catalogo-vpfe-hab.dian.gov.co/User/Login
- Odoo Enterprise, módulo oficial de Colombia: https://www.odoo.com/documentation/20.0/es/applications/finance/fiscal_localizations/colombia.html

## Licencia del módulo

La carpeta [modulo/](modulo/) es software de la OCA y de IKU Solutions (Yan Chirino), con licencia **AGPL-3** ([LICENSE](modulo/LICENSE)), adaptado a Odoo 20. El resto de esta guía es CC BY 4.0, como todo el repositorio.
