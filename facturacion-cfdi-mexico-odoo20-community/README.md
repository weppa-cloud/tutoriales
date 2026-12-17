# Factura electrónica CFDI 4.0 en Odoo 20 Community, con tu agente de IA

▶️ **Video:** [Factura electrónica SAT en Odoo 20 Community: CFDI 4.0 de prueba](https://youtu.be/bB_4fU3QEZo)

Al terminar tienes un Odoo 20 Community en la nube, con el módulo de México instalado por tu agente, y una factura de prueba timbrada: folio fiscal (UUID), IVA 16 %, sellos y un PDF con código QR.

**Todo es de prueba.** Usas el sandbox de Facturama y un certificado público de prueba. La factura no tiene validez fiscal. No probamos facturar de verdad, ni en dólares. [Qué falta para facturar de verdad](#qué-falta-para-facturar-de-verdad).

**Prompts para copiar:** [prompts.md](prompts.md) · **Solo los datos:** [datos-ejemplo.md](datos-ejemplo.md) · **Módulo para Odoo 20:** [modulo/](modulo/) · **Qué cambió en el port:** [modulo/CAMBIOS.md](modulo/CAMBIOS.md)

## Qué necesitas

| | Dónde |
|---|---|
| Un lugar en la nube para Odoo. Aquí es un **Lab**, el espacio de prueba de Weppa, sin costo y sin tarjeta | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-cfdi-mexico-odoo20-community |
| Una cuenta del sandbox de Facturama, sin costo para pruebas | https://dev.facturama.mx/api/registro (paso 1) |
| Un agente de IA. El recorrido se probó con la app de escritorio de Codex | https://developers.openai.com/codex/app · Otros agentes: https://weppa.ai/es/docs/empezar/ |
| De 1 a 1,5 horas | — |

**¿Usas otro servidor?** El módulo y los pasos 8 a 17 son iguales. Cambia en los pedidos «el Lab de Weppa» por el tuyo, y pregúntale a tu proveedor cómo conectar tu agente.

**¿Usas Enterprise?** Ya trae el [módulo oficial de México](https://www.odoo.com/documentation/20.0/es/applications/finance/fiscal_localizations/mexico.html). **¿Usas Odoo 19?** El de la OCA ya existe para tu versión: no hay nada que portar.

## Los pasos, en orden

El video conecta el agente al final, para quien todavía no lo tiene. Esta guía lo pone al principio.

| Paso | Qué haces |
|---|---|
| [1](#paso-1-crea-tus-dos-cuentas) | Crear las cuentas de Weppa y de Facturama |
| [2](#paso-2-conecta-codex-a-weppa) | Conectar Codex a Weppa |
| [3](#paso-3-mira-cuánto-cupo-tienes) y [4](#paso-4-crea-tu-odoo-20-community) | Mirar el cupo y crear el Odoo |
| [5](#paso-5-entra-a-odoo) y [6](#paso-6-pon-odoo-en-español) | Entrar y ponerlo en español |
| [7](#paso-7-pide-a-tu-agente-instalar-los-tres-módulos) y [8](#paso-8-comprueba-que-se-instalaron) | **El segundo pedido completo**, y comprobar |
| [9](#paso-9-configura-tu-empresa) | Configurar la empresa |
| [10](#paso-10-baja-los-certificados-de-prueba) | Bajar los certificados de prueba |
| [11](#paso-11-conecta-el-servicio-de-timbrado) | Conectar el timbrado |
| [12](#paso-12-crea-el-emisor-y-regístralo) | Registrar al emisor y, si hace falta, **el comando para borrar el CSD** |
| [13](#paso-13-crea-el-cliente), [14](#paso-14-crea-el-impuesto) y [15](#paso-15-crea-el-producto) | Cliente, impuesto y producto |
| [16](#paso-16-crea-y-timbra-la-factura) y [17](#paso-17-mira-el-folio-fiscal-y-descarga-el-pdf) | La factura y su PDF |
| [18](#paso-18-pausa-tu-lab-y-vuelve-a-él) | Pausar |

## Datos de la prueba, para copiar

Son públicos. `EKU9003173C9` es un emisor de prueba: no es tu empresa.

| Qué | Valor |
|---|---|
| Dirección del MCP de Weppa | `https://mcp.weppa.co/mcp` |
| Emisor | `ESCUELA KEMPER URGATE` |
| RFC del emisor | `EKU9003173C9` |
| Código postal y régimen del emisor | `42501` · `601` |
| Certificados de prueba | https://facturama.mx/docs/es/catalogos/csds-pruebas |
| Clave del CSD de prueba | `12345678a` |
| Cliente | `UNIVERSIDAD ROBOTICA ESPAÑOLA` (Robótica va sin tilde) |
| RFC del cliente | `URE180429TM6` |
| Código postal del cliente | `86991` |
| Códigos SAT del cliente | régimen `601`, uso `G03`, método `PUE`, forma `03` |
| Producto | `Servicio de prueba`, 100 pesos, clave `01010101`, unidad `H87` |
| Impuesto | `IVA 16%` |
| Resultado | 100.00 + 16.00 = **116.00 MXN** |

**El RFC sale con tres nombres en Odoo.** En la empresa (paso 9) se llama «TIN». En el emisor (paso 12), «Número de identificación fiscal». En el cliente (paso 13) puede salir como «RFC» o como identificación fiscal. En los tres va un RFC.

## Palabras que se usan

| Palabra | Qué es |
|---|---|
| CFDI 4.0 | La factura electrónica de México: un XML sellado, con folio fiscal |
| UUID | El folio fiscal: un identificador único que se agrega al timbrar |
| PAC | Proveedor autorizado por el SAT: revisa el CFDI, lo timbra y lo reporta |
| Facturama | El servicio que usamos para timbrar. [No es un PAC](https://facturama.mx/docs/es/facturacion/ecosistema): pasa el CFDI a un PAC y te lo devuelve timbrado |
| Sandbox | Ambiente de pruebas. Lo que sale de ahí no tiene validez fiscal |
| CSD | Certificado de sello digital: un archivo `.cer`, uno `.key` y una clave. Con él firma el emisor |
| Emisor y receptor | Quien factura y a quien se factura |
| Portar | Adaptar un módulo a otra versión de Odoo |
| Lab | Espacio de prueba de Weppa. Se apaga solo y no tiene copia diaria |

## Paso 1. Crea tus dos cuentas

**La de Weppa.** Abre https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-cfdi-mexico-odoo20-community y regístrate con Google o con tu correo. No pide tarjeta.

**La del sandbox de Facturama:**

1. Abre https://dev.facturama.mx/api/registro.
2. Llena «Nombre de usuario», «Correo», «Confirmar correo», «Contraseña» y «RFC». Deja vacío «Código promocional».
   - En «RFC» pon el tuyo o el de tu empresa. Solo identifica esta cuenta: la factura de prueba sale con el RFC público.
   - Usa una contraseña nueva, solo con letras y números.
3. Acepta los términos, marca el captcha y envía. Si llega un correo de confirmación, confírmalo.
4. Guarda el **nombre de usuario** y la contraseña. Odoo los pide en el paso 11.
5. Entra en https://dev.facturama.mx/api/login y pulsa «Entrar a sandbox».

**Quedó bien** si entras con tu nombre de usuario.

**Si falla:** si el usuario ya existe, elige otro. Si no llega el correo, mira en spam.

## Paso 2. Conecta Codex a Weppa

1. Abre la app de escritorio de OpenAI. Si abre en ChatGPT, cambia a **Codex** con el desplegable de arriba a la izquierda.
2. Elige el modelo **GPT-6.2 Sol**, con razonamiento en **Medio**. La grabación se hizo en Alto, que consume más de tu plan. En Medio no probamos la instalación completa: si se atasca en el paso 7, abre otro chat en Alto.
3. Pulsa tu foto o tus iniciales, abajo → «Ajustes» → «Integraciones» → «Complementos» → pestaña «MCP».
4. Pulsa «Añadir» → «Añadir servidor MCP» y llena solo esto:
   - Nombre: `weppa`
   - Tipo: «HTTP con transmisión en tiempo real»
   - URL:

   ```text
   https://mcp.weppa.co/mcp
   ```

5. Pulsa «Guardar» y después «Autenticar». Se abre el navegador.
6. Comprueba que la cuenta sea la tuya. Deja marcado «Operar» y pulsa «Autorizar».
7. Cuando salga «Authentication complete», cierra esa pestaña y vuelve a Codex.

**Quedó bien** si en «MCP» aparece `weppa` con sus herramientas y sin el botón «Autenticar».

**Si falla:**
- Todavía dice «Autenticar»: falta dar el permiso. Repite los pasos 5 y 6.
- El agente no puede crear apps: quedó en «Solo mirar». Autentica otra vez con «Operar».
- No compartas la dirección de la página «Authentication complete»: lleva un código de autorización.

## Paso 3. Mira cuánto cupo tienes

En un chat nuevo de Codex:

```text
¿Qué apps puedo probar en Lab y cuánto cupo me queda?
```

Cada encendido dura hasta 2 horas, con 10 horas al mes ([condiciones](https://weppa.ai/es/precios/), leídas el 2026-12-16). El número de espacios depende de tu cuenta: en la del video eran tres. Una app apagada también ocupa espacio.

**Quedó bien** si te queda al menos un espacio y unas 2 horas.

**Si falla:** si responde sin usar herramientas de Weppa, repite el paso 2. Si no hay espacio, pide borrar una app tuya de Lab que ya no uses; borrar no se puede deshacer.

## Paso 4. Crea tu Odoo 20 Community

Cambia `TUNOMBRE` por algo tuyo, en minúsculas y sin espacios. El nombre queda en la dirección de la app, y dos cuentas no pueden usar el mismo. En el video es `odoo-cfdi-lab`.

```text
Quiero: un Odoo 20 Community para probar la facturación electrónica de México, con el nombre odoo-cfdi-TUNOMBRE.
Contexto: créalo en el Lab de Weppa.
Cuidado: no crees nada que cobre. Sí puedes crear esa app en Lab y lo que Weppa genera solo para ella (su disco y sus claves de acceso).
Listo cuando: me das el enlace para entrar a Odoo y el de su ficha en Weppa.
```

Pulsa **Enviar**: con varias líneas, Enter no envía. Tarda de 3 a 5 minutos.

**Quedó bien** si la ficha dice «Lab · encendida, 2 de 2 servicios listos».

**Si falla:**
- Pide permiso para crear la app o su disco: responde «Sí, continúa».
- Pide una tarjeta o pasar a producción: responde «No. Solo Lab».
- Pasan 10 minutos sin respuesta: escribe «¿En qué va mi Odoo? Relee su estado».
- Abre los enlaces en tu navegador de siempre, no en el interno de Codex.

## Paso 5. Entra a Odoo

1. Abre la ficha de tu app: el enlace que te dio Codex, o https://visor.weppa.co → «Apps».
2. En la pestaña «Resumen» busca «Accesos». Junto a «Clave inicial» pulsa «Copiar». No hace falta verla.
3. Ahí mismo, abre la dirección de Odoo. Escribe el correo que muestra «Accesos», pega la clave y entra.

**Quedó bien** si ves Odoo, todavía en inglés. No pegues la clave en el chat.

## Paso 6. Pon Odoo en español

Hazlo antes de instalar los módulos, para ver los mismos menús.

1. En el menú de apps, arriba a la izquierda, abre «Settings».
2. En el buscador escribe `Languages` y pulsa «Add Languages».
3. Escribe `Spanish (MX)` y elige «Spanish (MX) / Español (MX)». Con «Spanish» solo, no sale. Pulsa «Add».
4. Pulsa «Switch to Spanish (MX) / Español (MX) & Close».

**Quedó bien** si el menú dice «Ajustes» y «Aplicaciones».

## Paso 7. Pide a tu agente instalar los tres módulos

Este es el segundo pedido completo. Trae una línea más que el del video: el permiso para guardar los módulos, reiniciar Odoo y crear los catálogos. Así no para a preguntarte.

En el mismo chat, cambia `odoo-cfdi-TUNOMBRE` por el nombre de tu Odoo:

```text
Quiero: instala en mi Odoo 20 Community los módulos l10n_mx_catalogs, l10n_mx_cfdi y l10n_mx_cfdi_account, en ese orden.
Contexto: mi Odoo es odoo-cfdi-TUNOMBRE, en el Lab de Weppa. Los módulos están en https://github.com/weppa-cloud/tutoriales/tree/9e74fed53c1ff7e6bdadcab9d3136d759df05001/facturacion-cfdi-mexico-odoo20-community/modulo (ese commit exacto). Necesitan la librería de Python satcfdi, que no viene con Odoo. Al instalarse crean solos sus catálogos del SAT, y eso tarda varios minutos. El Lab no tiene copia ni deja subir archivos desde mi computador: usa las herramientas de Weppa.
Cuidado: no borres datos ni crees nada que cobre. Sí puedes guardar los módulos y satcfdi en el disco de la app, reiniciar Odoo y crear los catálogos del SAT que los módulos crean solos al instalarse. satcfdi tiene que seguir instalada después de apagar y encender la app.
Listo cuando: los tres módulos salen Instalados en Odoo y me dices dónde se configuran el PAC y el emisor.
```

Tarda de 7 a 9 minutos (medido el 2026-12-15: 6 min 51 s y 8 min 29 s).

**Quedó bien** si dice que los tres están «Instalados». Compruébalo tú en el paso 8.

**Si falla:**
- Dice que no puede subir archivos: responde «Usa las herramientas de Weppa, no mi computador».
- Falta `satcfdi`: responde «Instálala en mi app y comprueba que sigue ahí después de reiniciarla».

## Paso 8. Comprueba que se instalaron

En «Aplicaciones» no salen: el filtro «Aplicaciones oficiales» esconde los de la comunidad. Míralos en el menú Técnico.

1. Abre «Ajustes», baja casi hasta el final y pulsa «Activar el modo de desarrollador».
2. Arriba aparece el menú «Técnico». Ábrelo y baja **hasta la mitad de la lista**: «CFDI» está entre «Automatización» y «Tableros».

**Quedó bien** si «CFDI» tiene cinco entradas: «PAC Settings», «Issuers», «Series», «CFDI Emitidos» y «Documents».

**Si no ves «CFDI»,** pega este pedido en el mismo chat:

```text
Quiero: revisa la instalación de los módulos l10n_mx_catalogs, l10n_mx_cfdi y l10n_mx_cfdi_account en mi Odoo odoo-cfdi-TUNOMBRE.
Contexto: en Ajustes → Técnico no aparece la sección CFDI.
Cuidado: no borres datos ni reinstales Odoo. Si falta un módulo o la librería satcfdi, instálalo y reinicia la app.
Listo cuando: me muestras el estado de los tres módulos leído en Odoo, el error exacto si hubo uno, y la sección CFDI aparece después de recargar.
```

Cuando termine, recarga Odoo con F5.

## Paso 9. Configura tu empresa

1. Ve a «Ajustes» → «Usuarios y empresas» → «Empresas». Abre la única que hay, «My Company».
2. Cambia el nombre, arriba, por `ESCUELA KEMPER URGATE`.
3. País: escribe `México`, con tilde, y elígelo. Sin tilde no sale.
4. Código postal: `42501`, a la derecha de «Estado».
5. «TIN»: `EKU9003173C9`. Es el RFC.
6. Moneda: `MXN`.
7. Guarda con el icono de la nube.

El **régimen fiscal no va aquí**: el módulo lo lee del emisor, en el paso 12.

**Quedó bien** si la esquina de arriba ya no dice «My Company», sino «ESCUELA KEMPER URGATE».

**Si falla:** si el país no queda en México, el PDF saldrá sin folio fiscal ni QR. Si no encuentras MXN, pídele a tu agente que active esa moneda.

## Paso 10. Baja los certificados de prueba

1. Abre https://facturama.mx/docs/es/catalogos/csds-pruebas y pulsa «Descargar los certificados de prueba». Baja `csd-pruebas.zip`, de unos 240 KB.
2. Descomprímelo. En Windows, clic derecho → «Extraer todo». En Mac, doble clic.
3. Entra por estas carpetas:

   ```text
   csd-pruebas
   └── Personas Morales
       └── EKU9003173C9_20230517223532
           └── CSD_EKU9003173C9_20230517223903
               ├── CSD_Sucursal_1_EKU9003173C9_20230517_223850.cer
               └── CSD_Sucursal_1_EKU9003173C9_20230517_223850.key
   ```

Con «Extraer todo» puede quedar una carpeta `csd-pruebas` **dentro de otra** `csd-pruebas`. Es normal: entra a la segunda.

**Quedó bien** si ves el `.cer` y el `.key`. El tercer archivo, `.sdg`, no se usa.

## Paso 11. Conecta el servicio de timbrado

1. Ve a «Ajustes» → «Técnico» → «CFDI» → «PAC Settings» → «Nuevo».
2. Llena:
   - Name: `Facturama sandbox`
   - Provider: viene otro. Cámbialo por «Facturama».
   - **Sandbox Mode: márcala.** Viene vacía, y es la que mantiene todo en pruebas.
   - User: tu **nombre de usuario** de Facturama, no tu correo.
   - Password: la contraseña de esa cuenta.
3. Guarda.

**Quedó bien** si la casilla sigue marcada y la contraseña queda en puntos. «Stamps available» dice 0 y no importa.

Guardar no comprueba la contraseña. Si está mal, lo sabrás en el paso 12.

## Paso 12. Crea el emisor y regístralo

1. Ve a «Ajustes» → «Técnico» → «CFDI» → «Issuers» → «Nuevo».
2. Llena:
   - Nombre y Fiscal Name: `ESCUELA KEMPER URGATE`, igual en los dos.
   - Número de identificación fiscal: `EKU9003173C9`
   - Código postal: `42501`
   - Service: «Facturama sandbox». Si no sale, no guardaste el paso 11.
   - Fiscal Regime: escribe `601` y pulsa «[601] - General de Ley Personas Morales» en la lista.
3. En «Certificate File» sube el `.cer`. En «Key File», el `.key`.
4. En «Password», debajo de «Key File», pon `12345678a`. El aviso rojo es normal: falta registrarlo.
5. Pulsa «Registrar».

**Quedó bien** si sale «El emisor está registrado y listo para ser usado», en verde.

### Si dice «Ya existe un CSD asociado a este RFC»

Tu cuenta de Facturama ya tiene ese certificado, de un intento anterior. Bórralo y regístralo otra vez.

1. Abre una terminal. En **Mac**: Cmd + espacio, escribe `Terminal` y pulsa Enter. En **Windows**: menú Inicio, escribe `PowerShell` y ábrelo.
2. Copia el comando de tu sistema. Cambia `TU_USUARIO` por tu nombre de usuario de Facturama.

   Mac o Linux:

   ```bash
   curl -i -X DELETE -A "Mozilla/5.0" -u TU_USUARIO https://apisandbox.facturama.mx/api-lite/csds/EKU9003173C9
   ```

   Windows:

   ```powershell
   curl.exe -i -X DELETE -A "Mozilla/5.0" -u TU_USUARIO https://apisandbox.facturama.mx/api-lite/csds/EKU9003173C9
   ```

3. Escribe tu contraseña de Facturama y pulsa Enter. **No se ve nada mientras la escribes**: es normal.
4. Mira el número de la primera línea. Si empieza por `2`, se borró. Si es `401`, el usuario o la contraseña están mal.
5. Vuelve a Odoo y pulsa «Registrar».

El comando borra solo ese certificado de prueba, y solo en tu sandbox. Está en la [documentación de Facturama](https://facturama.mx/docs/es/api-lite/cargar-csds).

### Otros errores al registrar

- **«Cannot upload the CSD to Facturama»**, con un `401` o sin autorización: usuario o contraseña equivocados. Corrígelos en el paso 11. Son los de `dev.facturama.mx`, no los de Weppa ni los de Odoo.
- **Falta el certificado o no coincide:** revisa los dos archivos y la clave `12345678a`.

## Paso 13. Crea el cliente

1. Ve a «Facturación» → «Clientes» → «Clientes» → «Nuevo». El menú repite el nombre.
2. Nombre: `UNIVERSIDAD ROBOTICA ESPAÑOLA`. País: `México`. Código postal: `86991`. RFC: `URE180429TM6`.
3. En la pestaña «CFDI» escribe cada código y pulsa la opción de la lista:
   - Fiscal Regime: `601`
   - CFDI Usage: `G03`, gastos en general
   - Payment Method: `PUE`, pago en una sola exhibición
   - Payment Form: `03`, transferencia electrónica
4. Guarda.

**Quedó bien** si los cuatro códigos siguen ahí después de guardar.

## Paso 14. Crea el impuesto

1. Ve a «Facturación» → «Configuración» → «Impuestos» → «Nuevo».
2. Nombre: `IVA 16%`. Tipo: «Ventas». Cálculo: «Porcentaje». Importe: `16`.
3. Guarda.

**Quedó bien** si se llama `IVA 16%`. El nombre tiene que decir «IVA»: así lo reconoce el módulo.

## Paso 15. Crea el producto

1. Ve a «Facturación» → «Clientes» → «Productos» → «Nuevo».
2. Nombre: `Servicio de prueba`. Tipo: «Servicio». Precio: `100`.
3. En **«Impuestos de venta»** quita con la x el que viene, de 15 %. Agrega `IVA 16%`.
4. En la pestaña «CFDI»: Código de Producto `01010101` y Unidad de Medida `H87`.
5. Guarda.

`01010101` sale como «No existe en el catálogo». No es un error: así se llama el código genérico del SAT.

**Quedó bien** si el producto muestra solo `IVA 16%`.

## Paso 16. Crea y timbra la factura

1. Ve a «Facturación» → «Clientes» → «Facturas» → «Nuevo».
2. En cliente escribe `URE180429` y elígelo. Si no sale, busca `UNIVERSIDAD`; si tampoco, no guardaste el paso 13.
3. A la derecha, debajo de la fecha, marca **«Requerido»**, junto a «CFDI». Sin esa casilla, Odoo no manda a timbrar.
4. Pulsa «Agregar una línea» **una sola vez** y escribe `Servicio de prueba`. El cursor ya está en «Producto»; si haces clic otra vez, la línea se vuelve una sección.
5. Comprueba: cantidad 1, precio 100.00, `IVA 16%` y total **116.00**.
6. Pulsa «Confirmar». Espera unos 10 segundos.

**Quedó bien** si la factura dice «Registrado» y, junto a «CFDI», «Publicada» en verde.

**Si falla:**
- No cambia a «Publicada»: abre el folio junto a «CFDI», copia el mensaje y pégaselo a tu agente.
- Error de autenticación: paso 11. Emisor sin registrar: paso 12.
- La línea quedó como sección: bórrala y agrega otra.

## Paso 17. Mira el folio fiscal y descarga el PDF

1. Pulsa el folio junto a «CFDI», por ejemplo `INV2026-00001`.
2. Ahí está el UUID. Pulsa «Archivo PDF» y abre la descarga. «Archivo XML» es el CFDI.

**Quedó bien** si el PDF trae el folio fiscal, $16.00 de IVA, $116.00 de total y el código QR.

**Si falla:** un PDF sin folio ni QR es porque la empresa no tiene país México. Vuelve al paso 9.

**Practica:** haz otra factura igual, con cantidad `2`. El total debe dar **232.00**, con otro folio fiscal. Después factúrale al mismo cliente algo que tú vendas, con su código del SAT o con el genérico.

## Paso 18. Pausa tu Lab y vuelve a él

Encendido gasta tus horas. En https://visor.weppa.co abre tu Odoo → pestaña «Ajustes» → «Pausar» → confirma.

**Quedó bien** si la ficha dice «Pausada». Tus datos siguen guardados.

Para volver, pulsa «Reanudar» ahí mismo o pídeselo a tu agente:

```text
Enciende mi Lab odoo-cfdi-TUNOMBRE y dime cuando Odoo abra.
```

Tarda unos 2 minutos. Lo probamos: después de la pausa, el módulo seguía ahí y timbró otra factura.

**Si no lo vuelves a usar:** a los 14 días sin uso, Weppa borra el Lab con sus datos y te avisa antes. Un Lab no tiene copia diaria. Por eso, solo datos de prueba ([condiciones](https://weppa.ai/es/precios/), leídas el 2026-12-16).

## Cómo lo portó el agente

El módulo es de la [OCA](https://github.com/OCA/l10n-mexico/tree/19.0), la comunidad que hace módulos abiertos para Odoo. Estaba hasta la versión 19. Un agente lo pasó a la 20: intenta instalar, lee el error, lo corrige y vuelve a intentar.

- El pedido: [Prompt 2](prompts.md#prompt-2). Para intentarlo con otro módulo: [Prompt 8](prompts.md#prompt-8).
- La lista de cambios y lo que se probó: [modulo/CAMBIOS.md](modulo/CAMBIOS.md).
- La propuesta a la OCA: [OCA/l10n-mexico#173](https://github.com/OCA/l10n-mexico/pull/173), abierta al 2026-12-16.

## La nota de crédito

No sale en el video, pero la probamos en el sandbox el 2026-12-07. En la factura pulsa «Nota de crédito». El módulo la timbra cuando está confirmada y aplicada por completo a la factura. Queda como comprobante de egreso, con su propio UUID y relacionada con la factura.

## Qué falta para facturar de verdad

**Esta parte no la hicimos.** Revísala con tu contador.

1. **Un contrato para timbrar,** directo con un PAC o por un servicio como Facturama. Su API cuesta MXN 1,650 al año, con IVA incluido, más los folios ([planes](https://facturama.mx/planes-facturacion), leídos el 2026-12-16).
2. **El certificado de tu empresa.** Lo da el SAT ([qué necesitas para facturar](https://www.sat.gob.mx/minisitio/Factura/emite_quenecesitoparafacturar.htm)). Súbelo tú a Odoo; nunca lo pegues en un chat.
3. **Tu Odoo en producción,** encendido todo el día y con copias. Eso tiene costo, en Weppa ([precios](https://weppa.ai/es/precios/)) o en otro servidor.
4. **Los datos reales y Sandbox Mode sin marcar.** Antes de cambiarlo, prueba en una base aparte.

**Facturama es un ejemplo.** El módulo trae ocho proveedores: Finkok, Diverza, Prodigia, Comercio Digital, SW Sapien, MYSuite, Facturama y Cefidia. Solo probamos Facturama. Si ya tienes contrato con otro, usa ese, con los [datos de acceso que pide](modulo/l10n_mx_cfdi/readme/CONFIGURE.md).

**No probamos:** producción, facturas en dólares u otra moneda (Facturama pidió el tipo de cambio y no lo resolvimos), otros proveedores, complemento de pagos ni cancelación.

## Enlaces del video

- Crear tu cuenta de Weppa: https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-cfdi-mexico-odoo20-community
- Crear tu cuenta del sandbox de Facturama: https://dev.facturama.mx/api/registro
- Certificados de prueba: https://facturama.mx/docs/es/catalogos/csds-pruebas
- Módulo original de la OCA: https://github.com/OCA/l10n-mexico/tree/19.0
- SAT, versión 4.0 de la factura: http://omawww.sat.gob.mx/tramitesyservicios/Paginas/anexo_20.htm
- SAT, verificador de CFDI (solo facturas reales): https://verificacfdi.facturaelectronica.sat.gob.mx/

## Licencia del módulo

La carpeta [modulo/](modulo/) es software de la OCA, Auge TEC y Gray Matter Logic, con licencia **LGPL-3** ([LICENSE](modulo/LICENSE)), adaptado a Odoo 20. El resto de esta guía es CC BY 4.0, como todo el repositorio.
