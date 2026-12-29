from __future__ import annotations

from dataclasses import dataclass, field

from .recharging_station_version_structure import (
    RechargingStationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStation(RechargingStationVersionStructure):
    """
    A PARKING with bays specifically equipped for recharging VEHICLEs.
    +v2.0.

    Attributes:
        id: Identifier of RECHARGING STATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
