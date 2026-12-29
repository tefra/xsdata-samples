from __future__ import annotations

from dataclasses import dataclass, field

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .derived_view_structure import DerivedViewStructure
from .direction_view import DirectionView
from .flexible_line_ref import FlexibleLineRef
from .line_ref import LineRef
from .line_view import LineView
from .link_sequence_projection_ref import LinkSequenceProjectionRef
from .multilingual_string import MultilingualString
from .route_ref import RouteRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RouteDerivedViewStructure(DerivedViewStructure):
    """
    Type for ROUTE VIEW.

    Attributes:
        route_ref:
        vehicle_mode: PT MODE of ROUTE.
        name: Name of Link Sequence.
        flexible_line_ref_or_line_ref_or_line_view:
        direction_view:
        link_sequence_projection_ref:
    """

    class Meta:
        name = "Route_DerivedViewStructure"

    route_ref: RouteRef | None = field(
        default=None,
        metadata={
            "name": "RouteRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "VehicleMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    flexible_line_ref_or_line_ref_or_line_view: (
        FlexibleLineRef | LineRef | LineView | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FlexibleLineRef",
                    "type": FlexibleLineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineView",
                    "type": LineView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    direction_view: DirectionView | None = field(
        default=None,
        metadata={
            "name": "DirectionView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    link_sequence_projection_ref: LinkSequenceProjectionRef | None = field(
        default=None,
        metadata={
            "name": "LinkSequenceProjectionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
