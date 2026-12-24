from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeSpecialNavigationSystemBaseTypeValue(StrEnum):
    LORANA = "LORANA"
    LORANC = "LORANC"
    LORAND = "LORAND"
    DECCA = "DECCA"
    GNSS = "GNSS"
