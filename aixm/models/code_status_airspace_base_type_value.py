from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeStatusAirspaceBaseTypeValue(StrEnum):
    AVBL_FOR_ACTIVATION = "AVBL_FOR_ACTIVATION"
    ACTIVE = "ACTIVE"
    IN_USE = "IN_USE"
    INACTIVE = "INACTIVE"
    INTERMITTENT = "INTERMITTENT"
