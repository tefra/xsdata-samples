from __future__ import annotations

from dataclasses import dataclass, field

from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoutingVersionStructure(UsageParameterVersionStructure):
    """
    Type for ROUTING.

    Attributes:
        is_restricted: Whether restricted to certain routes.
        return_route_identical: Whether return must be same as outward.
        forwards_only: Passenger may only take routes that proceed in a
            single direction. (They may not use product to achieve a
            return trip for the cost of a single trip by purchasing a
            circular route and making a journey break).
        cross_border: Whether route crosses a border.
    """

    class Meta:
        name = "Routing_VersionStructure"

    is_restricted: bool | None = field(
        default=None,
        metadata={
            "name": "IsRestricted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    return_route_identical: bool | None = field(
        default=None,
        metadata={
            "name": "ReturnRouteIdentical",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    forwards_only: bool | None = field(
        default=None,
        metadata={
            "name": "ForwardsOnly",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cross_border: bool | None = field(
        default=None,
        metadata={
            "name": "CrossBorder",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
