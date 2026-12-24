from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.afir_facility_location import AfirFacilityLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LocationExtensionType:
    class Meta:
        name = "_LocationExtensionType"

    afir_facility_location: AfirFacilityLocation | None = field(
        default=None,
        metadata={
            "name": "afirFacilityLocation",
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
