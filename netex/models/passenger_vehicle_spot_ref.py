from __future__ import annotations

from dataclasses import dataclass

from .passenger_vehicle_spot_ref_structure import (
    PassengerVehicleSpotRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleSpotRef(PassengerVehicleSpotRefStructure):
    """
    Reference to a PASSENGER VEHICLE SPOT. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
