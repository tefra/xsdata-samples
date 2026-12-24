from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVehicleTypeRefStructureType(StrEnum):
    COMPOUND_TRAIN = "CompoundTrain"
    POWERED_TRAIN = "PoweredTrain"
    TRAIN = "Train"
    UNPOWERED_TRAIN = "UnpoweredTrain"
    VEHICLE_TYPE = "VehicleType"
