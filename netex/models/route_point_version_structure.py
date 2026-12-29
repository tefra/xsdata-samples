from __future__ import annotations

from dataclasses import dataclass, field

from .point_version_structure import PointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoutePointVersionStructure(PointVersionStructure):
    """
    Type for ROUTE POINT.

    Attributes:
        via_flag: Whether point is a VIA point.
        border_crossing: Whether ROUTE POINT is a border crossing, that
            is a point at which an international boundary between two
            countries may be crossed.
    """

    class Meta:
        name = "RoutePoint_VersionStructure"

    via_flag: bool | None = field(
        default=None,
        metadata={
            "name": "ViaFlag",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    border_crossing: bool | None = field(
        default=None,
        metadata={
            "name": "BorderCrossing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
