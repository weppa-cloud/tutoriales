# Prompts · Facturación electrónica CFDI 4.0 en Odoo 20 Community

Los prompts del video y algunos más. Cambia `TUNOMBRE` por algo tuyo, en minúsculas y sin espacios.

| Paso de la [guía](README.md) | Prompt |
|---|---|
| 3 · Mirar el cupo | [5](#prompt-5) |
| 4 · Crear el Odoo | [1](#prompt-1) |
| 7 · Instalar los tres módulos | [2b](#prompt-2b) |
| 8 · Revisar la instalación, si no aparece CFDI | [6](#prompt-6) |
| 18 · Encender otra vez el Lab | [7](#prompt-7) |
| Cómo se portó el módulo | [2](#prompt-2) |
| Intentarlo con otro módulo | [8](#prompt-8) |
| Comprobaciones extra | [3](#prompt-3) y [4](#prompt-4) |

## Prompt 1

**Un Odoo 20 Community en el Lab**

```text
Quiero: un Odoo 20 Community para probar la facturación electrónica de México, con el nombre odoo-cfdi-TUNOMBRE.
Contexto: créalo en el Lab de Weppa.
Cuidado: no crees nada que cobre. Sí puedes crear esa app en Lab y lo que Weppa genera solo para ella (su disco y sus claves de acceso).
Listo cuando: me das el enlace para entrar a Odoo y el de su ficha en Weppa.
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
Quiero: instala en mi Odoo 20 Community los módulos l10n_mx_catalogs, l10n_mx_cfdi y l10n_mx_cfdi_account, en ese orden.
Contexto: mi Odoo es odoo-cfdi-TUNOMBRE, en el Lab de Weppa. Los módulos están en https://github.com/weppa-cloud/tutoriales/tree/9e74fed53c1ff7e6bdadcab9d3136d759df05001/facturacion-cfdi-mexico-odoo20-community/modulo (ese commit exacto). Necesitan la librería de Python satcfdi, que no viene con Odoo. Al instalarse crean solos sus catálogos del SAT, y eso tarda varios minutos. El Lab no tiene copia ni deja subir archivos desde mi computador: usa las herramientas de Weppa.
Cuidado: no borres datos ni crees nada que cobre. Sí puedes guardar los módulos y satcfdi en el disco de la app, reiniciar Odoo y crear los catálogos del SAT que los módulos crean solos al instalarse. satcfdi tiene que seguir instalada después de apagar y encender la app.
Listo cuando: los tres módulos salen Instalados en Odoo y me dices dónde se configuran el PAC y el emisor.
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

## Prompt 5

**Mirar cuánto Lab te queda**

```text
¿Qué apps puedo probar en Lab y cuánto cupo me queda?
```

## Prompt 6

**Revisar la instalación, si no aparece CFDI**

```text
Quiero: revisa la instalación de los módulos l10n_mx_catalogs, l10n_mx_cfdi y l10n_mx_cfdi_account en mi Odoo odoo-cfdi-TUNOMBRE.
Contexto: en Ajustes → Técnico no aparece la sección CFDI.
Cuidado: no borres datos ni reinstales Odoo. Si falta un módulo o la librería satcfdi, instálalo y reinicia la app.
Listo cuando: me muestras el estado de los tres módulos leído en Odoo, el error exacto si hubo uno, y la sección CFDI aparece después de recargar.
```

## Prompt 7

**Encender otra vez el Lab**

```text
Enciende mi Lab odoo-cfdi-TUNOMBRE y dime cuando Odoo abra.
```

## Prompt 8

**Portar otro módulo**

Cambia lo que está entre `< >`. Úsalo en un Odoo de prueba.

```text
Quiero: porta a Odoo <versión nueva> el módulo <nombre>, desde la versión <versión de origen> que está en <repositorio y rama>.
Contexto: mi Odoo Community de prueba es <nombre de la app y dónde está>. Trabaja sobre una copia del código y respeta su licencia y sus autores.
Cuidado: no borres datos ni toques producción. No crees nada que cobre. Las contraseñas las pongo yo.
Listo cuando: el módulo queda instalado sin errores, veo funcionar <el resultado que quieres ver en pantalla> y me das una lista con qué cambiaste, por qué y qué quedó sin probar.
```

Quedó bien cuando lo ves en pantalla, no cuando el agente dice que terminó.
