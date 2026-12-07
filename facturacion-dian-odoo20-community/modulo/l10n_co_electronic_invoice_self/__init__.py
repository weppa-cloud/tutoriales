# Copyright 2025 IKU Solutions - Yan Chirino <yan.chirino@iku.solutions>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
# Odoo 20 (Weppa): xmlsig y xmltodict van vendorizados en lib/ porque la imagen
# odoo:20 no los trae y la app no puede instalar paquetes de Python.
import os
import sys

_LIB = os.path.join(os.path.dirname(__file__), "lib")
if _LIB not in sys.path:
    sys.path.append(_LIB)

from . import models
from . import wizards
