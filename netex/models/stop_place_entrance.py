from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .stop_place_entrance_version_structure import (
    StopPlaceEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceEntrance(StopPlaceEntranceVersionStructure):
    """
    Passenger Entrance to a STOP PLACE.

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
