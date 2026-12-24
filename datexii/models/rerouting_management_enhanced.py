from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.location import Location
from datexii.models.multilingual_string import MultilingualString
from datexii.models.rerouting_type_enum_2 import ReroutingTypeEnum2
from datexii.models.route_description import RouteDescription

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class ReroutingManagementEnhanced:
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    type_value: ReroutingTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    binding_traffic_regulation: bool | None = field(
        default=None,
        metadata={
            "name": "bindingTrafficRegulation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    preventive_measure: bool | None = field(
        default=None,
        metadata={
            "name": "preventiveMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    routing_origin: list[Location] = field(
        default_factory=list,
        metadata={
            "name": "routingOrigin",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    routing_through: list[Location] = field(
        default_factory=list,
        metadata={
            "name": "routingThrough",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    routing_destination: list[Location] = field(
        default_factory=list,
        metadata={
            "name": "routingDestination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    original_route: RouteDescription | None = field(
        default=None,
        metadata={
            "name": "originalRoute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    alternative_route: list[RouteDescription] = field(
        default_factory=list,
        metadata={
            "name": "alternativeRoute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
