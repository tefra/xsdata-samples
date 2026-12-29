from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class RampTurningSpacePositionEnumeration(StrEnum):
    """
    Allowed values for the positions of a turning space for a ramp.
    """

    NONE = "none"
    BOTTOM = "bottom"
    TOP = "top"
    TOP_AND_BOTTOM = "topAndBottom"
