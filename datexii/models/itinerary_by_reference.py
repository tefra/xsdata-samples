from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.itinerary import Itinerary
from datexii.models.predefined_itinerary_versioned_reference import (
    PredefinedItineraryVersionedReference,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class ItineraryByReference(Itinerary):
    predefined_itinerary_reference: PredefinedItineraryVersionedReference = (
        field(
            metadata={
                "name": "predefinedItineraryReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            }
        )
    )
    itinerary_by_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_itineraryByReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
