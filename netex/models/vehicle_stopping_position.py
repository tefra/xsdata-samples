from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .vehicle_stopping_position_version_structure import (
    VehicleStoppingPositionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleStoppingPosition(VehicleStoppingPositionVersionStructure):
    """
    Designated Position within a VEHICLE STOPPING PLACE for a Vehicle to
    stop.

    Attributes:
        url: Default URL for ADDRESSABLE PLACE.
        image: Default image for ADDRESSABLE PLACE.
        postal_address:
        road_address: ADDRESS of a numbered building on a named road.
        members: POINTs in GROUP OF POINTs.
        id: Identifier of VEHICLE STOPPING POSITION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    url: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    image: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    postal_address: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    road_address: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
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
