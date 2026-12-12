# Qué cambió al portar el módulo de Odoo 19 a Odoo 20

Base: OCA/l10n-colombia, rama `19.0`, commit `00cf6ed1` (2026-04-03), módulos `l10n_co_electronic_invoice` (19.0.1.0.0) y `l10n_co_electronic_invoice_self` (19.0.2.0.0). Probado el 2026-12-06 sobre la imagen `odoo:20` (20.0 FINAL), sin datos de demostración.

## Cambios de Odoo 20

| Qué cambió en Odoo 20 | Qué se hizo |
|---|---|
| Los permisos ya no son `ir.model.access` sino `ir.access` (`id,name,model_id,group_id/id,operation,domain`) | `security/ir.model.access.csv` pasa a `security/ir.access.csv` |
| No existe `l10n_latam_base` ni `l10n_latam.identification.type` | Se usan los campos nativos `l10n_co_dian_id_code` y `l10n_co_dian_id_value` de `l10n_co`. La cédula del consumidor final va en `additional_identifiers` (`CO_CC`) |
| No existe el modelo `res.bank` | Se quitó `data/res_bank.xml` (lista de bancos; no la usa la factura) |
| No existe `company_type` en el contacto | Las vistas usan `is_company` |
| La vista de unidades se llama `uom.uom_uom_view_form` | Se cambió la herencia |
| La dirección de la empresa del informe está en `web.company_address_list` | Se cambió la herencia del PDF |
| `_get_last_sequence_domain` devuelve un objeto `SQL`, no `(where, params)` | Se reescribió el filtro por tipo de documento con `SQL` |
| Los adjuntos no tienen `datas`; se usa `raw` (bytes) | Se cambió en el envío, la firma y el ZIP |
| QWeb ya no procesa `t-raw`: el `<soap:Body>` del sobre para la DIAN salía **vacío** (en Demostración no se nota porque no se envía) | El sobre usa `t-out` y el cuerpo va como `Markup` |
| `_name_search` ya no decide la búsqueda por nombre: al escribir, la actividad económica (CIIU) mostraba los 503 códigos y «Responsabilidades» daba error | Los dos modelos declaran `_rec_names_search` y `_compute_display_name` |
| La imagen `odoo:20` no trae `xmlsig` ni `xmltodict` | Van en `lib/` y `__init__.py` las agrega al `sys.path` |

## Un error del módulo original (también en la 19.0)

En **modo Demostración**, la respuesta simulada de la DIAN traía un CUFE inventado y pisaba el CUFE real calculado en el XML. El PDF y el QR mostraban un CUFE distinto al del XML firmado. Ahora la respuesta simulada usa el CUFE del XML.

## Cómo se comprobó (2026-12-06)

- Instalación limpia en Odoo 20 con `es_CO`.
- Factura `SETP990000000` y nota crédito `NC1` aceptadas en Demostración, con XML firmado y AttachedDocument.
- El CUFE recalculado con la fórmula del Anexo Técnico (SHA-384) coincide con el `cbc:UUID` del XML y con el de la factura.
- PDF con QR, CUFE, resolución, régimen y responsabilidades.
- (2026-12-07) El sobre SOAP firmado de `SendTestSetAsync` y `SendBillSync` se arma con el método WCF, el ZIP del XML en `contentFile` y la firma WS-Security. Se armó, no se envió.
- (2026-12-12) Instalación limpia: buscar `4752` devuelve un código, `ferreter` devuelve tres y `R-99` devuelve «R-99-PN No aplica – Otros *». La factura de prueba sigue aceptada en Demostración.

**No probado:** los modos Habilitación y Producción contra la DIAN real, el documento soporte, la exportación ni los eventos RADIAN.

Versión para la OCA (sin `lib/`, dependencias por pip): [OCA/l10n-colombia#33](https://github.com/OCA/l10n-colombia/pull/33).
