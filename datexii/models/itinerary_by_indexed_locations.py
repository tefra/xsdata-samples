from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.itinerary import Itinerary
from datexii.models.location_contained_in_itinerary import (
    LocationContainedInItinerary,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class ItineraryByIndexedLocations(Itinerary):
    location_contained_in_itinerary: list[LocationContainedInItinerary] = (
        field(
            default_factory=list,
            metadata={
                "name": "locationContainedInItinerary",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )
    itinerary_by_indexed_locations_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_itineraryByIndexedLocationsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
