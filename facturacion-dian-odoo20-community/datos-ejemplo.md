# Datos de ejemplo

Son datos inventados para el modo Demostración. **No los uses en producción.** En producción van los de tu RUT y los que te entrega la DIAN.

## Empresa

| Campo | Valor |
|---|---|
| Nombre | Panadería La Espiga SAS |
| NIT | 901234567-7 |
| Dirección | Calle 10 # 20-30, Medellín, Antioquia, 050001 |
| Régimen fiscal | Impuesto sobre las ventas – IVA |
| Actividad económica (CIIU) | 1081 · Elaboración de productos de panadería |

## Diario de ventas (pestaña DIAN, modo Demostración)

| Campo | Valor |
|---|---|
| Modo de operación | Demostración |
| Tipo de resolución | FACTURA ELECTRÓNICA DE VENTA |
| Resolución | 18760000001 |
| Prefijo | SETP |
| Rango | 990000000 a 995000000 |
| Fechas de la resolución | 2026-01-01 a 2027-12-31 |
| Clave técnica | fc8eac422eba16e22ffd8c6f94b3f40a6e38162c |

## Cliente

| Campo | Valor |
|---|---|
| Nombre | Cafetería El Roble SAS |
| NIT | 900373115-3 |
| Dirección | Carrera 43A # 1-50, Medellín |
| Régimen fiscal | Impuesto sobre las ventas – IVA |

## Producto e impuesto

| Campo | Valor |
|---|---|
| Producto | Pan tajado 500 g |
| Referencia interna | PAN-500 |
| Precio | 8.500 |
| Impuesto | IVA 19 %, tipo DIAN 01 |

## Factura y nota crédito

- Factura: 120 unidades. Primer número esperado: `SETP990000000`.
- Nota crédito: concepto «devolución parcial», 20 unidades.
