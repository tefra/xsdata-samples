from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAircraftEngineBaseTypeValue(StrEnum):
    JET = "JET"
    PISTON = "PISTON"
    TURBOPROP = "TURBOPROP"
    ELECTRIC = "ELECTRIC"
    ALL = "ALL"
