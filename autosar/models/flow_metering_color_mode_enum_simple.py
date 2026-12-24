from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class FlowMeteringColorModeEnumSimple(StrEnum):
    """
    :cvar COLOR_AWARE: Flow Metering color aware mode.
    :cvar COLOR_BLIND: Flow Metering color blind mode.
    """

    COLOR_AWARE = "COLOR-AWARE"
    COLOR_BLIND = "COLOR-BLIND"
