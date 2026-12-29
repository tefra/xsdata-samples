from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleModelProfileRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VehicleModelProfile.
    """

    CAR_MODEL_PROFILE = "CarModelProfile"
    CYCLE_MODEL_PROFILE = "CycleModelProfile"
