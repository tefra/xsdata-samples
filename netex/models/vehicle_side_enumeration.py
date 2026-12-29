from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class VehicleSideEnumeration(StrEnum):
    """
    Allowed values for Relation to vehicle of Entrance.

    Attributes:
        LEFT_SIDE: Entrance is on left side of VEHICLE.
        RIGHT_SIDE: Entrance is on right side of VEHICLE.
        FRONT_END: Entrance is on front end of VEHICLE.
        BACK_END: Entrance is on back end of VEHICLE.
        INTERNAL: Entrance is interior to VEHICLE.
        ABOVE: Entrance is above VEHICLE.
        BELOW: Entrance is below VEHICLE.
    """

    LEFT_SIDE = "leftSide"
    RIGHT_SIDE = "rightSide"
    FRONT_END = "frontEnd"
    BACK_END = "backEnd"
    INTERNAL = "internal"
    ABOVE = "above"
    BELOW = "below"
