from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .stop_place_vehicle_entrance_version_structure import (
    StopPlaceVehicleEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceVehicleEntrance(StopPlaceVehicleEntranceVersionStructure):
    """
    A physical entrance or exit to/from a SITE for a VEHICLE.

    May be a door, barrier, gate or other recognizable point of access.

    Attributes:
        members: POINTs in GROUP OF POINTs.
        id: Identifier of STOP PLACE ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    members: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
