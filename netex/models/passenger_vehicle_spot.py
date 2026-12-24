from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_vehicle_spot_version_structure import (
    PassengerVehicleSpotVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleSpot(PassengerVehicleSpotVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
