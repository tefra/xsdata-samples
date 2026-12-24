from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAlternativeModeOfOperationRefStructureType(StrEnum):
    ALTERNATIVE_MODE_OF_OPERATION = "AlternativeModeOfOperation"
    VEHICLE_POOLING = "VehiclePooling"
    VEHICLE_RENTAL = "VehicleRental"
    VEHICLE_SHARING = "VehicleSharing"
