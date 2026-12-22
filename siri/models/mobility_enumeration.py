from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


class MobilityEnumeration(StrEnum):
    """
    Identification of mobility USER NEEDs.
    """

    WHEELCHAIR = "wheelchair"
    ASSISTED_WHEELCHAIR = "assistedWheelchair"
    MOTORIZED_WHEELCHAIR = "motorizedWheelchair"
    WALKING_FRAME = "walkingFrame"
    RESTRICTED_MOBILITY = "restrictedMobility"
    OTHER_MOBILITY_NEED = "otherMobilityNeed"
