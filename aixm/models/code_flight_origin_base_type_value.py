from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeFlightOriginBaseTypeValue(StrEnum):
    NTL = "NTL"
    INTL = "INTL"
    ALL = "ALL"
    HOME_BASED = "HOME_BASED"
