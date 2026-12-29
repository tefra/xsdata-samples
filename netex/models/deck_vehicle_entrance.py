from __future__ import annotations

from dataclasses import dataclass, field

from .deck_vehicle_entrance_version_structure import (
    DeckVehicleEntranceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckVehicleEntrance(DeckVehicleEntranceVersionStructure):
    """
    A normal entrance for passengers to or within a DECK. +v2.0.

    Attributes:
        id: Identifier of DECK VEHICLE ENTRANCE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
