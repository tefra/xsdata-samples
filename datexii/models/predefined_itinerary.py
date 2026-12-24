from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.itinerary import Itinerary
from datexii.models.multilingual_string import MultilingualString
from datexii.models.predefined_location import PredefinedLocation
from datexii.models.predefined_location_reference import (
    PredefinedLocationReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedItinerary(PredefinedLocationReference):
    predefined_itinerary_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "predefinedItineraryName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    itinerary: Itinerary | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    predefined_location: list[PredefinedLocation] = field(
        default_factory=list,
        metadata={
            "name": "predefinedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    predefined_itinerary_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_predefinedItineraryExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
