from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeReflectorBaseTypeValue(StrEnum):
    TOUCHDOWN = "TOUCHDOWN"
    RUNWAY_END = "RUNWAY_END"
    REFERENCE = "REFERENCE"
