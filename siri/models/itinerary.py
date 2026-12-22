from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.destination_abstract import DestinationAbstract
from siri.models.extension_type import ExtensionType
from siri.models.group_of_locations import GroupOfLocations
from siri.models.location import Location

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class Itinerary(GroupOfLocations):
    location_contained_in_itinerary: list[
        Itinerary.LocationContainedInItinerary
    ] = field(
        default_factory=list,
        metadata={
            "name": "locationContainedInItinerary",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "min_occurs": 1,
        },
    )
    route_destination: list[DestinationAbstract] = field(
        default_factory=list,
        metadata={
            "name": "routeDestination",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    itinerary_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "itineraryExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )

    @dataclass(kw_only=True)
    class LocationContainedInItinerary(Location):
        index: int = field(
            metadata={
                "type": "Attribute",
            }
        )
