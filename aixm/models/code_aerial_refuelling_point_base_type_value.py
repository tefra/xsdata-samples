from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAerialRefuellingPointBaseTypeValue(StrEnum):
    INITIAL = "INITIAL"
    CONTROL = "CONTROL"
    CHECK = "CHECK"
    EXIT = "EXIT"
    ENTRY = "ENTRY"
    ANCHOR = "ANCHOR"
    PATTERN = "PATTERN"
