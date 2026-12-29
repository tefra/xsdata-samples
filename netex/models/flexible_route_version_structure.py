from __future__ import annotations

from dataclasses import dataclass, field

from .flexible_route_type_enumeration import FlexibleRouteTypeEnumeration
from .route_version_structure import RouteVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleRouteVersionStructure(RouteVersionStructure):
    """
    Type for a FLEXIBLE ROUTE.

    Attributes:
        flexible_route_type: Type of FLEXIBLE ROUTE.
    """

    class Meta:
        name = "FlexibleRoute_VersionStructure"

    flexible_route_type: FlexibleRouteTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FlexibleRouteType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
