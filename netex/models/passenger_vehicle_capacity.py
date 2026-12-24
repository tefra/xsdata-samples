from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_vehicle_capacity_structure import (
    PassengerVehicleCapacityStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleCapacity(PassengerVehicleCapacityStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
