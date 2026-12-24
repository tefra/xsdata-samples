from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .locatable_spot_version_structure import LocatableSpotVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageSpotVersionStructure(LocatableSpotVersionStructure):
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
