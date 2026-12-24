from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.street_works import StreetWorks

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadworksExtensionType:
    class Meta:
        name = "_RoadworksExtensionType"

    street_works: StreetWorks | None = field(
        default=None,
        metadata={
            "name": "streetWorks",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
