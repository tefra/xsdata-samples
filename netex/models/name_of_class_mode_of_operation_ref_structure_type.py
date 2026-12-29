from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassModeOfOperationRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ModeOfOperation.
    """

    ALTERNATIVE_MODE_OF_OPERATION = "AlternativeModeOfOperation"
    PERSONAL_MODE_OF_OPERATION = "PersonalModeOfOperation"
    VEHICLE_POOLING = "VehiclePooling"
    VEHICLE_RENTAL = "VehicleRental"
    VEHICLE_SHARING = "VehicleSharing"
