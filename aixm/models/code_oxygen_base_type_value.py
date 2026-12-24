from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeOxygenBaseTypeValue(StrEnum):
    LPOX = "LPOX"
    HPOX = "HPOX"
    LHOX = "LHOX"
    LOX = "LOX"
    OXRB = "OXRB"
    HOXRB = "HOXRB"
    LOXRB = "LOXRB"
    OX = "OX"
