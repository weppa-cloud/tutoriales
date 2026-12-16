# Datos de ejemplo · CFDI 4.0 en modo de pruebas

Son los datos de prueba públicos que reparte Facturama. **No tienen validez fiscal.** Úsalos solo con el modo de pruebas del PAC activado.

## Certificado de sello digital (CSD) de prueba

Descárgalos de Facturama: https://facturama.mx/docs/es/catalogos/csds-pruebas

En el zip: `csd-pruebas` → `Personas Morales` → `EKU9003173C9_20230517223532` → `CSD_EKU9003173C9_20230517223903`. Usa estos dos archivos, con la contraseña `12345678a`:

- `CSD_Sucursal_1_EKU9003173C9_20230517_223850.cer`
- `CSD_Sucursal_1_EKU9003173C9_20230517_223850.key`

Al descomprimir puede quedar una carpeta `csd-pruebas` dentro de otra.

## Emisor

| Campo | Valor |
|---|---|
| RFC | `EKU9003173C9` |
| Razón social | `ESCUELA KEMPER URGATE` |
| Código postal (lugar de expedición) | `42501` |
| Régimen fiscal | `601` · General de Ley Personas Morales |

## Cliente (receptor)

| Campo | Valor |
|---|---|
| RFC | `URE180429TM6` |
| Razón social | `UNIVERSIDAD ROBOTICA ESPAÑOLA` |
| Código postal | `86991` |
| Régimen fiscal | `601` |
| Uso del CFDI | `G03` · Gastos en general |
| Método de pago | `PUE` · Pago en una sola exhibición |
| Forma de pago | `03` · Transferencia electrónica de fondos |

## Producto

| Campo | Valor |
|---|---|
| Nombre | `Servicio de prueba` |
| Clave de producto o servicio | `01010101` (sale como «No existe en el catálogo»: es el genérico) |
| Clave de unidad | `H87` · Pieza |
| Precio | 100,00 MXN |
| Impuesto | IVA 16 % (el nombre del impuesto debe contener «IVA») |

Con estos datos, la factura sale por 116,00 MXN: 100,00 de subtotal y 16,00 de IVA.
