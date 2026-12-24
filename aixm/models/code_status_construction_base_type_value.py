from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeStatusConstructionBaseTypeValue(StrEnum):
    IN_CONSTRUCTION = "IN_CONSTRUCTION"
    COMPLETED = "COMPLETED"
    DEMOLITION_PLANNED = "DEMOLITION_PLANNED"
    IN_DEMOLITION = "IN_DEMOLITION"
