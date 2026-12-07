# Librerías incluidas

La imagen oficial `odoo:20` no trae estas dos librerías de Python, y en una app administrada no siempre se pueden instalar paquetes. Por eso van aquí, sin cambios, y `__init__.py` las agrega al `sys.path`.

| Librería | Versión | Licencia | Fuente |
|---|---|---|---|
| xmlsig | 1.0.1 | AGPL-3 / LGPL-3 (ver archivo) | https://pypi.org/project/xmlsig/1.0.1/ |
| xmltodict | 1.0.6 | MIT | https://pypi.org/project/xmltodict/1.0.6/ |

Si tu servidor ya las tiene (`pip install xmlsig xmltodict`), se usan las instaladas, porque esta carpeta va al final del `sys.path`.
