from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_vehicle_capacity_structure import (
    PassengerVehicleCapacityStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleCapacity(PassengerVehicleCapacityStructure):
    """
    Total number of passenger vehicles s that can be carried by a VEHICLE
    of this type.

    Attributes:
        id: Identifier of PASSENGER VEHICLE CAPACITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
