from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .parking_version_structure import ParkingVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStationVersionStructure(ParkingVersionStructure):
    """
    Type for a RECHARGING Station.

    Attributes:
        total_power: Total power available to all bays in station.
    """

    class Meta:
        name = "RechargingStation_VersionStructure"

    total_power: Decimal | None = field(
        default=None,
        metadata={
            "name": "TotalPower",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
