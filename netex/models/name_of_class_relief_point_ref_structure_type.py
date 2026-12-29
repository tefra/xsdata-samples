from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassReliefPointRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ReliefPoint.
    """

    GARAGE_POINT = "GaragePoint"
    PARKING_POINT = "ParkingPoint"
    RELIEF_POINT = "ReliefPoint"
