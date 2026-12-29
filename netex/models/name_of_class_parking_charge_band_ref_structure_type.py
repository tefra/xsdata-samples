from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassParkingChargeBandRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ParkingChargeBand.
    """

    PARKING_CHARGE_BAND = "ParkingChargeBand"
