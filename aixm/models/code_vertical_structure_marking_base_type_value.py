from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeVerticalStructureMarkingBaseTypeValue(StrEnum):
    MONOCOLOUR = "MONOCOLOUR"
    CHEQUERED = "CHEQUERED"
    HBANDS = "HBANDS"
    VBANDS = "VBANDS"
    FLAG = "FLAG"
    MARKERS = "MARKERS"
