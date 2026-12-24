from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.destination import Destination
from datexii.models.extension_type import ExtensionType
from datexii.models.itinerary import Itinerary
from datexii.models.multilingual_string import MultilingualString
from datexii.models.network_management import NetworkManagement
from datexii.models.rerouting_management_type_enum_2 import (
    ReroutingManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ReroutingManagement(NetworkManagement):
    rerouting_management_type: list[ReroutingManagementTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "reroutingManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    rerouting_itinerary_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "reroutingItineraryDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    signed_rerouting: bool | None = field(
        default=None,
        metadata={
            "name": "signedRerouting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    alternative_route_identifier: str | None = field(
        default=None,
        metadata={
            "name": "alternativeRouteIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    entry: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    exit: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    road_or_junction_number: str | None = field(
        default=None,
        metadata={
            "name": "roadOrJunctionNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    alternative_route: list[Itinerary] = field(
        default_factory=list,
        metadata={
            "name": "alternativeRoute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    destination: Destination | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    rerouting_management_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_reroutingManagementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
