from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeLoadingBridgeBaseTypeValue(StrEnum):
    ARM = "ARM"
    MOVABLE_ARM = "MOVABLE_ARM"
    PORTABLE_RAMP = "PORTABLE_RAMP"
    PORTABLE_STAIRS = "PORTABLE_STAIRS"
