from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAlternativeModeOfOperationRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    AlternativeModeOfOperation.
    """

    ALTERNATIVE_MODE_OF_OPERATION = "AlternativeModeOfOperation"
    VEHICLE_POOLING = "VehiclePooling"
    VEHICLE_RENTAL = "VehicleRental"
    VEHICLE_SHARING = "VehicleSharing"
