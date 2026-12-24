from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeReferenceRoleBaseTypeValue(StrEnum):
    INTERSECTION = "INTERSECTION"
    RECNAV = "RECNAV"
    ATD = "ATD"
    RAD_DME = "RAD_DME"
