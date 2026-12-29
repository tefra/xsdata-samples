from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_vehicle_spot_version_structure import (
    PassengerVehicleSpotVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleSpot(PassengerVehicleSpotVersionStructure):
    """
    A designated space to park a passenger's vehicle onboard.+v2.0.

    Attributes:
        id: Identifier of PASSENGER VEHICLE SPOT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
