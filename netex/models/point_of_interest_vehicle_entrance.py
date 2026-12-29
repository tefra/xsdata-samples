from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .point_of_interest_vehicle_entrance_version_structure import (
    PointOfInterestVehicleEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestVehicleEntrance(
    PointOfInterestVehicleEntranceVersionStructure
):
    """
    A VEHICLE ENTRANCE to a POINT OF INTEREST.

    Attributes:
        members: POINTs in GROUP OF POINTs.
        id:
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
