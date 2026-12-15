# Prompts · Facturación electrónica DIAN en Odoo 20 Community, con tu agente de IA

Los prompts de la guía, en orden. Cópialos completos y cambia lo tuyo. Nunca pegues una clave en el chat.

## Prompt 1

**Pregunta cuánto cupo de Lab tienes** · minuto 2:34

```text
¿Qué apps puedo probar en Lab y cuánto cupo me queda?
```

Sigue si tienes al menos un espacio libre y 2 horas.

## Prompt 2

**Crea el Lab con Odoo 20 Community** · minuto 2:48

```text
Crea un Lab de Odoo 20 Community llamado «odoo-dian-TUNOMBRE» para probar la facturación electrónica. Cuando esté listo, dime su nombre, el enlace para entrar y el enlace a su ficha en Weppa, donde veo el usuario administrador y la clave inicial.
```

Cambia `TUNOMBRE` por algo tuyo, en minúsculas y sin espacios. Si pide permiso, responde: «Autorizo crear ese Lab gratis. No crees apps de pago.»

## Prompt 3

**Porta otro módulo a tu versión de Odoo** · minuto 6:00

```text
Porta el módulo <nombre> de Odoo <versión de origen> a Odoo <versión de destino> Community.
Código de origen: <repositorio, rama y commit>. Respeta su licencia y sus autores.
Trabaja en una copia y en una base de pruebas, nunca en producción.
Permiso: puedes crear la copia del código, una base de pruebas y, dentro de ella, los registros de prueba que necesites, incluido lo que el módulo crea solo al instalarse (catálogos, secuencias, contactos y parámetros). No crees apps ni nada con costo sin preguntarme.
Antes de cambiar nada, compara con el código de Odoo de la versión de destino y dame la lista de lo que ya no existe o cambió (modelos, campos, permisos, vistas, plantillas, librerías).
Después de cada cambio, instala el módulo en una base limpia y corrige hasta que no haya errores.
Que instale no basta: prueba a mano cada pantalla, cada búsqueda y el flujo principal, y revisa el contenido de los archivos que genera.
Se comprueba así: <resultado visible que debo ver>.
Al final entrégame una tabla con qué cambió, por qué, cómo lo comprobaste y qué quedó sin probar.
```

Cambia lo que está entre `< >`. Para seguir el tutorial no lo necesitas: el módulo de la DIAN ya está portado. El video muestra el mensaje corto que usé yo; este es más completo.

## Prompt 3b

**Si al portar pide permiso para algo que ya autorizaste** · minuto 6:00

```text
Autorizo crear eso solo para la prueba. No autorizo tocar producción, borrar ni nada con costo.
```

## Prompt 4

**Instala el módulo de la DIAN** · minuto 8:36

```text
Instala en mi app «TU-APP» (Odoo 20 Community, en mi cuenta de Weppa) los dos módulos de facturación electrónica DIAN de Colombia.

De dónde: repositorio público https://github.com/weppa-cloud/tutoriales, commit 7dd73bee62510dba3aa16fbe674a21c9e3cac934, carpeta facturacion-dian-odoo20-community/modulo. Ahí hay dos módulos de Odoo, versión 20.0.1.0.0, licencia AGPL-3: l10n_co_electronic_invoice y l10n_co_electronic_invoice_self. Usa exactamente ese commit, no la rama principal.

Qué hacer: haz primero una copia de seguridad de la app (si un Lab no lo permite, dímelo y sigue), copia esas dos carpetas a la carpeta de módulos propios, actualiza la lista de aplicaciones de Odoo, instala primero l10n_co_electronic_invoice y después l10n_co_electronic_invoice_self, y reinicia la app al terminar.

Permiso: autorizo instalar también los módulos de Odoo de los que esos dos dependen obligatoriamente, sin volver a preguntarme. También autorizo lo que estos módulos crean por sí solos al instalarse: sus catálogos (impuestos, medios de pago, responsabilidades, actividades económicas, códigos de producto, unidades y datos de Colombia), una secuencia interna, el formato de envío electrónico y el contacto «Consumidor Final». No instales ni cambies nada más, no toques otras apps de mi cuenta y no crees por tu cuenta empresas, clientes, facturas ni configuración: eso lo hago yo a mano en Odoo.

Cómo se comprueba: relee el estado real en Odoo y confirma que los dos módulos quedaron instalados y que la app volvió a estar funcionando; dime qué herramientas de Weppa llamaste y qué hizo cada una. Si algo te impide terminar, o necesitas que yo apruebe algo en Weppa, dímelo con las palabras exactas que debo pulsar. No digas «listo» hasta haberlo comprobado.
```

Cambia `TU-APP` por el nombre de tu Lab. Tarda entre 5 y 10 minutos. En un Lab, Codex dice que la copia de seguridad no se admite, y sigue: es normal.

## Prompt 4b

**Si al instalar pide permiso para algo que ya autorizaste** · minuto 8:36

```text
Autorizo que los dos módulos y sus dependencias obligatorias creen lo que traen al instalarse, incluido el contacto «Consumidor Final». No autorizo nada más.
```

No aceptes borrar, pagar ni tocar otra app.

## Prompt 4c

**Si la ficha de la empresa da error** · minuto 9:52

```text
Al abrir en Odoo la ficha de la empresa sale «¡Vaya! Ocurrió un error» con el detalle: «res.company.l10n_co_regimen_fiscal field is undefined». Reinicia mi app «TU-APP» y confirma releyendo el estado que vuelve a estar funcionando. No cambies nada más.
```

Cambia `TU-APP` por el nombre de tu Lab. Después, pulsa F5 en Odoo.

## Prompt 5

**Pausa y enciende tu Lab** · minuto 18:23

```text
Pausa mi Lab de Odoo.
```

Para volver otro día: `Enciende mi Lab de Odoo`. Si tienes varios, escribe el nombre.
