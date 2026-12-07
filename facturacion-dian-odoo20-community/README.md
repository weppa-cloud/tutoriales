# Facturación electrónica DIAN en Odoo 20 Community, sin Enterprise, con tu agente de IA

▶️ **Video:** próximamente

Al terminar, Odoo 20 Community emite una factura electrónica y una nota crédito en **modo Demostración**: XML firmado, CUFE, código QR y el documento para tu cliente. El módulo oficial de Odoo para la DIAN (`l10n_co_dian`) es solo para Enterprise. Aquí usamos el de la comunidad de Odoo (OCA), que estaba publicado hasta Odoo 19, y tu agente lo porta a Odoo 20.

El ejemplo es una panadería de prueba con datos inventados. Cámbiala por tu empresa.

**Prompts para copiar:** [prompts.md](prompts.md) · **Datos de ejemplo:** [datos-ejemplo.md](datos-ejemplo.md) · **Módulo ya portado:** [modulo/](modulo/) · **Qué cambió en el port:** [modulo/CAMBIOS.md](modulo/CAMBIOS.md)

## Qué necesitas

| | Dónde |
|---|---|
| Un Odoo 20 Community. Yo uso Weppa; también sirve tu propio servidor | Crea tu cuenta: https://visor.weppa.co/signup?utm_source=github&utm_campaign=facturacion-dian-odoo20-community |
| Tu agente conectado a Weppa | https://weppa.ai/es/docs/empezar/ |
| El módulo de la OCA (rama 19.0) | https://github.com/OCA/l10n-colombia/tree/19.0 |

**Probar gratis:** Weppa tiene un modo de prueba (Lab) para probar una app sin tarjeta, y Odoo 20 está en el Lab: https://weppa.ai/es/docs/prueba-en-lab/. Para dejarlo siempre encendido, con tu dominio y copia diaria, se pasa a Launch. Precios de hoy: https://weppa.ai/es/precios/

**¿Usas Enterprise?** Ahí ya tienes el módulo oficial (`l10n_co_dian`), con habilitación automática. Esta guía es para Community.

## Pasos

### 1 · Odoo 20 Community encendido

Pídele a tu agente un Odoo 20 en el Lab. [Prompt 1](prompts.md#prompt-1). Si lo tienes en tu servidor, sáltate este paso.

### 2 y 3 · El módulo, portado a Odoo 20 por tu agente

1. **Pídele que lo porte.** [Prompt 2](prompts.md#prompt-2). Lo intenta instalar, lee el error en los registros de tu app, lo corrige y vuelve a intentar.
2. **Si no quieres portarlo,** usa el que ya portamos: [modulo/](modulo/) y el [Prompt 2b](prompts.md#prompt-2b).
3. **Revisa lo que cambió tu agente.** Lo que encontramos nosotros está en [CAMBIOS.md](modulo/CAMBIOS.md).

### 4 · Los datos de la empresa

Esta parte la haces tú: son los datos de tu RUT. **Ajustes → Usuarios y empresas → Empresas → tu empresa.**

- NIT con el dígito de verificación al final, separado por un guion (`901234567-7`).
- Régimen fiscal y responsabilidades fiscales.
- Actividad económica (CIIU).

### 5 · El diario de ventas

**Contabilidad → Configuración → Diarios → Ventas → pestaña DIAN.**

- **Modo de operación: Demostración.** Firma con un certificado de prueba y **no envía nada a la DIAN**.
- Resolución, prefijo, rango de números, fechas y clave técnica: en Demostración van los de [datos-ejemplo.md](datos-ejemplo.md). En producción te los entrega la DIAN.

### 6 · Cliente, producto e impuesto

- **Cliente:** NIT con dígito, régimen y responsabilidades. Si falta un dato, el módulo no deja enviar la factura y te dice cuál falta.
- **Producto:** código UNSPSC o referencia interna.
- **Impuesto:** IVA 19 % con tipo DIAN `01` (**Contabilidad → Configuración → Impuestos**).

### 7 · La factura

Facturas → Nueva → cliente y producto → **Confirmar** → enviar a la DIAN. En Demostración, la respuesta es simulada. Debes ver en el chatter «[DEMO] Documento validado» y el CUFE; en los adjuntos, el XML firmado y el documento para tu cliente. El PDF trae el QR, el CUFE y la resolución.

**Compruébalo por fuera:** [Prompt 3](prompts.md#prompt-3) recalcula el CUFE con la fórmula de la DIAN y lo compara con el del XML.

### 8 · La nota crédito

En la factura: **Nota crédito**, motivo, concepto de corrección (por ejemplo, devolución parcial) y la cantidad. Confirma y envía: queda validada con su CUDE.

### 9 · De demostración a producción

Para facturar de verdad faltan tres cosas. **Esta parte no la hicimos contra la DIAN real.**

1. Un certificado de firma digital de una entidad acreditada por la ONAC.
2. Registrar tu software propio en la DIAN: ahí obtienes el identificador del software, el PIN y el TestSetId.
3. Pasar el set de pruebas en modo **Habilitación** (el diario ya trae esos campos) hasta quedar «Habilitado».

Revísalo antes con tu contador. Y prueba primero en una base de datos de pruebas.

## Problemas frecuentes

| Qué pasa | Qué haces |
|---|---|
| La fecha del XML no coincide con la de la factura | Pon tu usuario en la zona horaria `America/Bogota` (Preferencias) |
| «El diario requiere un tipo de documento» al confirmar | El diario de ventas debe usar documentos (tipo «Factura electrónica de Venta») y la empresa debe tener a Colombia como país fiscal |
| El módulo no carga por `xmlsig` o `xmltodict` | El módulo ya las trae en `lib/`. Si tu agente lo portó desde cero, pídele que las incluya o que las instale en tu servidor |
| El CUFE del PDF no coincide con el del XML | Es un error del módulo original en Demostración, corregido en [modulo/](modulo/) (ver CAMBIOS.md) |

## Enlaces del video

- Documentación de Odoo 20 sobre Colombia (módulo oficial, Enterprise): https://www.odoo.com/documentation/20.0/es/applications/finance/fiscal_localizations/colombia.html
- Repositorio de la OCA: https://github.com/OCA/l10n-colombia
- DIAN · proceso de registro y habilitación: https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/proceso-de-registro-y-habilitacion-como-facturador-electronico/
- DIAN · instructivo de registro y habilitación: https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/instructivo-de-registro-y-habilitacion-en-factura-electronica-dian/
- DIAN · requisitos para ser facturador electrónico: https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/requerimientos-para-ser-facturador-electronico/
- Odoo Español · proceso de habilitación DIAN (Enterprise): https://www.youtube.com/watch?v=zwubzYRaiv4

## Licencia del módulo

La carpeta [modulo/](modulo/) es software de la OCA y de IKU Solutions (Yan Chirino), con licencia **AGPL-3** ([LICENSE](modulo/LICENSE)), adaptado a Odoo 20. El resto de esta guía es CC BY 4.0, como todo el repositorio.
