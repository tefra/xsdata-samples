from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.location import Location

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationContainedInItinerary:
    class Meta:
        name = "_LocationContainedInItinerary"

    location: Location = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    index: int = field(
        metadata={
            "type": "Attribute",
        }
    )
