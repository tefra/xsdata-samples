from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .multilingual_string import MultilingualString
from .site_entrances_rel_structure import SiteEntrancesRelStructure
from .stop_place_component_version_structure import (
    StopPlaceComponentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class StopPlaceSpaceVersionStructure(StopPlaceComponentVersionStructure):
    """
    Type for a STOP PLACE SPACE.

    Attributes:
        boarding_use: Whether space can be used for boarding or en route
            to boarding. Default is true.
        alighting_use: Whether space can be used for alighting or en
            route to boarding. Default is true.
        label: Label for SPACE.
        entrances: ENTRANCEs to SPACE.
        length: Length of SPACE in metres.
        width: Width of SPACE in metres.
    """

    class Meta:
        name = "StopPlaceSpace_VersionStructure"

    boarding_use: bool | None = field(
        default=None,
        metadata={
            "name": "BoardingUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    alighting_use: bool | None = field(
        default=None,
        metadata={
            "name": "AlightingUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrances: SiteEntrancesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    length: Decimal | None = field(
        default=None,
        metadata={
            "name": "Length",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    width: Decimal | None = field(
        default=None,
        metadata={
            "name": "Width",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
