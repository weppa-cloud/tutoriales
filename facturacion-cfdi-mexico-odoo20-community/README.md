# Facturación electrónica CFDI 4.0 en Odoo 20 Community, sin Enterprise, con tu agente de IA

▶️ **Video:** próximamente

Al terminar, Odoo 20 Community timbra una factura y una nota de crédito **en el ambiente de pruebas de un PAC**: CFDI 4.0 sellado con tu certificado, folio fiscal (UUID), sello del SAT y un PDF con código QR. El módulo oficial de Odoo para México (`l10n_mx_edi`) es solo para Enterprise. Aquí usamos el de la comunidad de Odoo (OCA), que estaba publicado hasta Odoo 19, y tu agente lo porta a Odoo 20.

El ejemplo usa los datos de prueba públicos del SAT. Cámbialos por los de tu empresa.

**Prompts para copiar:** [prompts.md](prompts.md) · **Datos de ejemplo:** [datos-ejemplo.md](datos-ejemplo.md) · **Módulo ya portado:** [modulo/](modulo/) · **Qué cambió en el port:** [modulo/CAMBIOS.md](modulo/CAMBIOS.md)

## Qué necesitas

| | Dónde |
|---|---|
| Un Odoo 20 Community. Yo uso Weppa; también sirve tu propio servidor | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-cfdi-mexico-odoo20-community |
| Tu agente conectado a Weppa | https://weppa.ai/es/docs/empezar/ |
| El módulo de la OCA (rama 19.0) | https://github.com/OCA/l10n-mexico/tree/19.0 |
| Una cuenta de pruebas en un PAC. Yo uso Facturama | https://dev.facturama.mx/api/registro |

**Probar gratis:** Weppa tiene un modo de prueba (Lab) para probar una app sin tarjeta, y Odoo 20 está en el Lab: https://weppa.ai/es/docs/prueba-en-lab/. Para dejarlo siempre encendido, con tu dominio y copia diaria, se pasa a Launch. Precios de hoy: https://weppa.ai/es/precios/

**¿Usas Enterprise?** Ahí ya tienes el módulo oficial (`l10n_mx_edi`). **¿Usas Odoo 19?** El de la OCA ya existe para tu versión: no hay nada que portar. Esta guía es para Odoo 20 Community.

## Pasos

### 1 · Odoo 20 Community encendido

Pídele a tu agente un Odoo 20 en el Lab. [Prompt 1](prompts.md#prompt-1). Si lo tienes en tu servidor, sáltate este paso.

### 2 y 3 · El módulo, portado a Odoo 20 por tu agente

Son tres módulos: `l10n_mx_catalogs` (catálogos del SAT), `l10n_mx_cfdi` (arma, sella y timbra el CFDI) y `l10n_mx_cfdi_account` (lo conecta con facturas, notas de crédito y pagos). Necesitan la librería de Python `satcfdi`, que no viene con Odoo.

1. **Pídele que lo porte.** [Prompt 2](prompts.md#prompt-2). Lo intenta instalar, lee el error en los registros de tu app, lo corrige y vuelve a intentar.
2. **Si no quieres portarlo,** usa el que ya portamos: [modulo/](modulo/) y el [Prompt 2b](prompts.md#prompt-2b).
3. **Revisa lo que cambió tu agente.** Lo que encontramos nosotros está en [CAMBIOS.md](modulo/CAMBIOS.md).

La instalación tarda varios minutos: con el módulo llegan los catálogos del SAT (claves de producto, unidades, códigos postales, regímenes).

### 4 · La cuenta del PAC

En México la factura la timbra un PAC, un proveedor autorizado por el SAT. Facturama tiene un ambiente de pruebas gratis: https://dev.facturama.mx/api/registro

- La contraseña solo acepta letras y números.
- El captcha lo marcas tú.
- Tu agente puede llenar el formulario, pero **la contraseña no la pegues en el chat**: escríbela tú en Odoo (paso 6).

### 5 · El emisor y su certificado

Esta parte la haces tú: son los datos de tu constancia de situación fiscal. Activa el modo desarrollador y ve a **Ajustes → Técnico → CFDI → Issuers** (los menús del módulo están en inglés).

- RFC, razón social tal como está en la constancia, código postal y régimen fiscal.
- El certificado de sello digital (CSD): el archivo `.cer`, el archivo `.key` y su contraseña. **Súbelo tú; no se lo des a tu agente.** En pruebas usa los CSD de prueba del SAT ([datos-ejemplo.md](datos-ejemplo.md)); el real va solo en el Odoo de producción.
- **Registrar**: el módulo revisa que el certificado sea de ese RFC y lo sube al PAC.

### 6 · La configuración del PAC

**Ajustes → Técnico → CFDI → PAC Settings:** proveedor Facturama, tu usuario y tu contraseña, con el **modo de pruebas activado**.

### 7 · Cliente, producto e impuesto

- **Cliente:** RFC, razón social tal como está en su constancia, código postal, régimen fiscal y uso del CFDI. Si falta un dato, el módulo no deja timbrar y te dice cuál falta.
- **Producto:** clave de producto o servicio del SAT y clave de unidad (pestaña CFDI).
- **Impuesto:** IVA 16 %. El nombre del impuesto debe contener «IVA» (o «ISR», «IEPS»; «RET» si es retención): así el módulo sabe qué impuesto es.

### 8 · La factura

Facturas → Nueva → cliente y producto → en la pestaña CFDI revisa el método de pago (PUE) y la forma de pago → **Confirmar**. Odoo arma el CFDI, lo sella con tu certificado y lo manda a timbrar. Debes ver el documento CFDI publicado con su UUID y, en los adjuntos, el XML y el PDF. El PDF trae el folio fiscal, los sellos y el código QR.

**Compruébalo por fuera:** [Prompt 3](prompts.md#prompt-3) verifica el sello del XML con la llave pública de tu certificado.

### 9 · La nota de crédito

En la factura: **Nota de crédito**. El módulo la timbra cuando ya está aplicada a la factura (sin saldo pendiente): queda como comprobante de egreso con su propio UUID, relacionada con la factura (tipo de relación 01).

### 10 · De pruebas a producción

Para facturar de verdad faltan tres cosas. **Esta parte no la hicimos con un RFC real.**

1. Tu certificado de sello digital (CSD) del SAT.
2. Contratar timbres con el PAC. Los timbres se pagan al PAC, no a Odoo ni a Weppa. El módulo trae varios PAC; tú eliges.
3. Quitar el modo de pruebas en la configuración del PAC.

Las facturas de pruebas no aparecen en el verificador del SAT; las de producción sí. Revísalo antes con tu contador. Y prueba primero en una base de datos de pruebas.

## Problemas frecuentes

| Qué pasa | Qué haces |
|---|---|
| El módulo no instala: falta `satcfdi` | Pídele a tu agente que la instale en tu app y que compruebe que sigue ahí después de reiniciarla |
| «Ya existe un CSD asociado a este RFC» al registrar | El certificado ya está en el PAC (por ejemplo, de un intento anterior). Bórralo en el PAC o márcalo como registrado |
| El PAC responde que falta la descripción del concepto | El módulo original tomaba el nombre de la línea, que en Odoo 20 ya no trae el producto. Corregido en [modulo/](modulo/) (ver CAMBIOS.md) |
| El PDF no trae el folio fiscal ni el QR | La empresa debe tener a México como país fiscal (Ajustes → Contabilidad) |
| Factura en dólares: el PAC pide el tipo de cambio | No lo resolvimos en esta guía. Prueba primero en pesos (MXN) |
| La nota de crédito no se timbra | Debe estar confirmada y aplicada por completo a la factura timbrada |

## Enlaces del video

- Documentación de Odoo 20 sobre México (módulo oficial, Enterprise): https://www.odoo.com/documentation/20.0/es/applications/finance/fiscal_localizations/mexico.html
- Repositorio de la OCA: https://github.com/OCA/l10n-mexico
- Facturama · registro de la cuenta de pruebas: https://dev.facturama.mx/api/registro
- Facturama · CSD de prueba: https://facturama.mx/docs/es/catalogos/csds-pruebas
- SAT · factura electrónica: https://www.sat.gob.mx/portal/public/tramites/factura-electronica
- SAT · verificador de CFDI (solo facturas de producción): https://verificacfdi.facturaelectronica.sat.gob.mx/

## Licencia del módulo

La carpeta [modulo/](modulo/) es software de la OCA, Auge TEC y Gray Matter Logic, con licencia **LGPL-3** ([LICENSE](modulo/LICENSE)), adaptado a Odoo 20. El resto de esta guía es CC BY 4.0, como todo el repositorio.
