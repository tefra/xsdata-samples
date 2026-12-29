from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .locatable_spot_version_structure import LocatableSpotVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotVersionStructure(LocatableSpotVersionStructure):
    """
    Type for a LUGGAGE SPOT.

    Attributes:
        is_accessible_on_voyage: Whether LUGGAGE SPOT can be accessed
            during journey. Default is true.
        height_from_floor: Height of LUGGAGE SPOT from floor.
    """

    class Meta:
        name = "LuggageSpot_VersionStructure"

    is_accessible_on_voyage: bool | None = field(
        default=None,
        metadata={
            "name": "IsAccessibleOnVoyage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    height_from_floor: Decimal | None = field(
        default=None,
        metadata={
            "name": "HeightFromFloor",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
