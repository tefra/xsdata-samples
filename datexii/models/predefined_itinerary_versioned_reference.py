from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PredefinedItineraryVersionedReference(VersionedReference):
    class Meta:
        name = "_PredefinedItineraryVersionedReference"

    target_class: str = field(
        init=False,
        default="loc:PredefinedItinerary",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
