# Prompts · Facturación electrónica CFDI 4.0 en Odoo 20 Community

Los prompts del video, en orden. Cópialos y cambia lo de tu negocio.

## Prompt 1

**Un Odoo 20 Community en el Lab**

```text
Quiero: un Odoo 20 Community para probar la facturación electrónica de México.
Contexto: créalo en el Lab de Weppa.
Cuidado: no crees nada que cobre.
Listo cuando: me das el enlace y entro a Odoo.
```

La clave inicial de Odoo está en el panel de Weppa, no en el chat.

## Prompt 2

**Que tu agente porte el módulo a Odoo 20**

```text
Quiero: porta a Odoo 20 los módulos de facturación electrónica CFDI 4.0 de la OCA (l10n_mx_catalogs, l10n_mx_cfdi y l10n_mx_cfdi_account, rama 19.0 de OCA/l10n-mexico).
Contexto: mi Odoo 20 Community está en el Lab de Weppa. Voy a timbrar con Facturama en modo de pruebas.
Cuidado: no borres datos. La librería satcfdi tiene que seguir instalada después de reiniciar la app. El certificado y las contraseñas los pongo yo.
Listo cuando: los tres módulos quedan instalados y me dices qué cambiaste y por qué.
```

Si lo tienes en tu servidor, cambia el contexto: «mi Odoo 20 Community está en mi servidor, en <dónde>».

## Prompt 2b

**O instalar el módulo que ya portamos**

```text
Quiero: instala en mi Odoo 20 los módulos l10n_mx_catalogs, l10n_mx_cfdi y l10n_mx_cfdi_account de https://github.com/weppa-cloud/tutoriales/tree/main/facturacion-cfdi-mexico-odoo20-community/modulo
Contexto: mi Odoo 20 Community está en el Lab de Weppa. Necesitan la librería de Python satcfdi.
Cuidado: no borres datos. satcfdi tiene que seguir instalada después de reiniciar la app.
Listo cuando: los tres quedan instalados y me muestras dónde se configuran el PAC y el emisor.
```

## Prompt 3

**Comprobar el sello por fuera**

```text
Quiero: comprueba que el sello del CFDI de la factura <número> es válido.
Contexto: descarga el XML timbrado y verifica el atributo Sello contra la cadena original, con la llave pública del certificado que viene en el propio XML.
Cuidado: no cambies nada.
Listo cuando: me muestras el UUID, el número de certificado y si el sello es válido.
```

No le creas al agente: pídele la prueba.

## Prompt 4

**Correr las pruebas del módulo**

```text
Quiero: corre las pruebas automáticas de los módulos l10n_mx_cfdi y l10n_mx_cfdi_account en una base de datos de pruebas.
Contexto: mi Odoo 20 Community está en el Lab de Weppa.
Cuidado: no uses mi base de datos de trabajo; crea una aparte y bórrala al terminar.
Listo cuando: me dices cuántas pruebas pasan, cuántas fallan y, de las que fallan, si tocan código que cambiaste.
```
