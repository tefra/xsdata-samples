from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTimeStructureFactorRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TimeStructureFactor.
    """

    PARKING_CHARGE_BAND = "ParkingChargeBand"
    TIME_STRUCTURE_FACTOR = "TimeStructureFactor"
