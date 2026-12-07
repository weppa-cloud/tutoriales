# Prompts · Facturación electrónica DIAN en Odoo 20 Community

Los prompts del video, en orden. Cópialos y cambia lo de tu negocio.

## Prompt 1

**Un Odoo 20 Community en el Lab**

```text
Quiero: un Odoo 20 Community para probar la facturación electrónica de Colombia.
Contexto: créalo en el Lab de Weppa.
Cuidado: no crees nada que cobre.
Listo cuando: me das el enlace y entro a Odoo.
```

La clave inicial de Odoo está en el panel de Weppa, no en el chat.

## Prompt 2

**Que tu agente porte el módulo a Odoo 20**

```text
Quiero: porta a Odoo 20 el módulo de facturación electrónica DIAN de la OCA (l10n_co_electronic_invoice_self, rama 19.0 de OCA/l10n-colombia).
Contexto: mi Odoo 20 Community está en el Lab de Weppa.
Cuidado: no borres datos; usa el modo Demostración.
Listo cuando: el módulo queda instalado y una factura de prueba sale validada con su CUFE.
```

Si lo tienes en tu servidor, cambia el contexto: «mi Odoo 20 Community está en mi servidor, en <dónde>».

## Prompt 2b

**O instalar el módulo que ya portamos**

```text
Quiero: instala en mi Odoo 20 los módulos l10n_co_electronic_invoice y l10n_co_electronic_invoice_self de https://github.com/weppa-cloud/tutoriales/tree/main/facturacion-dian-odoo20-community/modulo
Contexto: mi Odoo 20 Community está en el Lab de Weppa.
Cuidado: no borres datos; usa el modo Demostración.
Listo cuando: los dos quedan instalados y me muestras dónde se configura el diario.
```

## Prompt 3

**Comprobar el CUFE por fuera**

```text
Quiero: comprueba que el CUFE de la factura SETP990000000 está bien calculado.
Contexto: recalcúlalo con la fórmula de la DIAN (SHA-384) a partir de los datos del XML firmado.
Cuidado: no cambies nada.
Listo cuando: me muestras la cadena (sin la clave técnica), el CUFE calculado, el del XML y el del PDF, y si coinciden.
```

No le creas al agente: pídele la prueba.
