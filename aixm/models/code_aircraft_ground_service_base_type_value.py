from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAircraftGroundServiceBaseTypeValue(StrEnum):
    DEICE = "DEICE"
    HAND = "HAND"
    HANGAR = "HANGAR"
    REPAIR = "REPAIR"
    REMOVE = "REMOVE"
