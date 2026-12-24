from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeFlightPurposeBaseTypeValue(StrEnum):
    SCHEDULED = "SCHEDULED"
    NON_SCHEDULED = "NON_SCHEDULED"
    PRIVATE = "PRIVATE"
    AIR_TRAINING = "AIR_TRAINING"
    AIR_WORK = "AIR_WORK"
    ALL = "ALL"
    PARTICIPANT = "PARTICIPANT"
