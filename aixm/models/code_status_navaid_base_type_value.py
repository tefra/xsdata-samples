from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeStatusNavaidBaseTypeValue(StrEnum):
    OPERATIONAL = "OPERATIONAL"
    UNSERVICEABLE = "UNSERVICEABLE"
    ONTEST = "ONTEST"
    INTERRUPT = "INTERRUPT"
    PARTIAL = "PARTIAL"
    CONDITIONAL = "CONDITIONAL"
    FALSE_INDICATION = "FALSE_INDICATION"
    FALSE_POSSIBLE = "FALSE_POSSIBLE"
    DISPLACED = "DISPLACED"
    IN_CONSTRUCTION = "IN_CONSTRUCTION"
