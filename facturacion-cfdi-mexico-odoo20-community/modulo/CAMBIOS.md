# Qué cambió al portar el módulo de Odoo 19 a Odoo 20

Base: OCA/l10n-mexico, rama `19.0`, commit `ae2b938` (2026-12-07), módulos `l10n_mx_catalogs` (19.0.1.1.1), `l10n_mx_cfdi` (19.0.2.3.0) y `l10n_mx_cfdi_account` (19.0.1.4.0). Probado el 2026-12-07 sobre la imagen `odoo:20` (20.0 FINAL) con `satcfdi` 26.11.1.

## Cambios de Odoo 20

| Qué cambió en Odoo 20 | Qué se hizo |
|---|---|
| Los permisos ya no son `ir.model.access` sino `ir.access` (`id,name,model_id,group_id/id,operation,domain`) | `security/ir.model.access.csv` pasa a `security/ir.access.csv` en los tres módulos |
| No existe `ir.rule` | Las reglas multiempresa pasan a filas de `ir.access` sin grupo, con su dominio. Las reglas de administrador (`1=1`) sobran |
| Los diseños del documento (`external_layout_*`) se rehicieron: ya no existen bold, striped ni boxed | El bloque CFDI (emisor, receptor, folio) va en el cuerpo común (`web.external_layout_body`) y la leyenda «representación impresa de un CFDI» en el pie común. Sirve con cualquier diseño |
| Los campos `Binary` guardan y devuelven bytes crudos (`BinaryValue`), no base64 | Se escribe con `BinaryBytes(...)` y se lee con `.content`. El QR del PDF usa `image_data_uri(...)`; antes la plantilla decodificaba el binario como texto y el PDF fallaba |
| Los adjuntos no tienen `datas`; se usa `raw` | Se cambió en la descarga de archivos y en la lectura del XML adjunto |
| La línea de la factura (`account.move.line.name`) ya no copia el nombre del producto, solo su descripción de venta | El PAC exige la descripción del concepto: se arma con el producto y la descripción de la línea (`_l10n_mx_cfdi_description`) |
| Odoo valida el formato del RFC | Las pruebas usan RFC válidos |
| La versión de los manifiestos | `20.0.x.y.z` |

## Fuera de Odoo

- **`satcfdi` no viene en la imagen `odoo:20`.** Hay que instalarla (`pip install satcfdi`) donde corre Odoo, y que siga ahí después de reiniciar.
- **La lista 69-B del SAT** (contribuyentes con operaciones presuntamente inexistentes): `satcfdi` guardaba su caché en la carpeta donde está instalada, donde el usuario de Odoo no puede escribir. Ahora va en la carpeta de datos de Odoo (`data_dir/l10n_mx_cfdi/`).

## Reglas de estilo de la rama 20.0 de la OCA

`pre-commit` de la 20.0 es más estricto (ruff, pylint-odoo). Cambios sin efecto en el comportamiento: `raise` sin nombre, `with` combinados, atributos de clase inmutables, cadenas de campo redundantes, `except` acotado donde se podía. Los `except Exception` que solo registran el error y siguen quedan marcados como intencionales, y las fechas del CFDI siguen siendo hora local sin zona, como pide el SAT.

## Cómo se comprobó (2026-12-07)

- Instalación limpia en Odoo 20, con datos de demostración y sin ellos.
- **Timbrado real en el ambiente de pruebas de Facturama:** factura con IVA 16 % (100,00 + 16,00 MXN), CFDI 4.0 sellado y timbrado con UUID; XML con `Impuesto="002"` y `TasaOCuota="0.160000"`.
- **Nota de crédito** aplicada por completo a esa factura: timbrada como egreso (`TipoDeComprobante="E"`), con su UUID y relacionada con la factura (`TipoRelacion="01"`).
- **Sello verificado por fuera:** el atributo `Sello` del XML es válido contra la cadena original con la llave pública del certificado.
- **PDF** con folio fiscal, número de certificado, sellos del emisor y del SAT, claves SAT del producto y código QR (la empresa debe tener a México como país fiscal). Odoo 20 también fallaba al imprimir un documento CFDI sin sus datos JSON: ahora esos campos quedan vacíos.
- **Pruebas automáticas,** corridas como en el CI de la OCA: 415 pruebas, 0 fallas, 3 saltadas. Las 3 son del módulo base y chocan a propósito con la extensión contable cuando está instalada; las cubren las pruebas de `l10n_mx_cfdi_account`. Se agregó una prueba que imprime la factura y comprueba el UUID y el QR.
- `pre-commit run --all-files` pasa con la configuración de la rama 20.0.

**No probado:** timbrado con un RFC y un CSD reales (producción), facturas en moneda extranjera (Facturama pidió el tipo de cambio y no se resolvió), otros PAC distintos de Facturama, complemento de pagos y cancelación ante el SAT.

Versión para la OCA: [OCA/l10n-mexico#173](https://github.com/OCA/l10n-mexico/pull/173).
