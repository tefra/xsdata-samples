from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeStatusOperationsBaseTypeValue(StrEnum):
    NORMAL = "NORMAL"
    DOWNGRADED = "DOWNGRADED"
    UNSERVICEABLE = "UNSERVICEABLE"
    WORK_IN_PROGRESS = "WORK_IN_PROGRESS"
