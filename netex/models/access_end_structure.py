from __future__ import annotations

from dataclasses import dataclass, field

from .all_modes_enumeration import AllModesEnumeration
from .place_ref_structure import PlaceRefStructure
from .point_ref_structure import PointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessEndStructure:
    """
    Type for ACCESS link end.

    Attributes:
        transport_mode: Identifier of MODE of end point of ACCESS link.
            Default is all modes.
        place_ref: Identifier of a PLACE at end point of ACCESS link.
        point_ref: Identifier of end point of ACCESS link.
    """

    transport_mode: AllModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "TransportMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "all",
        },
    )
    place_ref: PlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "PlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    point_ref: PointRefStructure | None = field(
        default=None,
        metadata={
            "name": "PointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
