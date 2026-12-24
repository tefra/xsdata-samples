from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.destination import Destination
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class Itinerary(LocationReference):
    route_destination: list[Destination] = field(
        default_factory=list,
        metadata={
            "name": "routeDestination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    itinerary_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_itineraryExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
