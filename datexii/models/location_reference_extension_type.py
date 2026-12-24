from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.facility_location import FacilityLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationReferenceExtensionType:
    class Meta:
        name = "_LocationReferenceExtensionType"

    facility_location: FacilityLocation | None = field(
        default=None,
        metadata={
            "name": "facilityLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
