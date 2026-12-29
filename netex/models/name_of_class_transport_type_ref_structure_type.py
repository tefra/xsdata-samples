from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassTransportTypeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    TransportType.
    """

    COMPOUND_TRAIN = "CompoundTrain"
    POWERED_TRAIN = "PoweredTrain"
    SIMPLE_VEHICLE_TYPE = "SimpleVehicleType"
    TRAIN = "Train"
    TRANSPORT_TYPE = "TransportType"
    UNPOWERED_TRAIN = "UnpoweredTrain"
    VEHICLE_TYPE = "VehicleType"
