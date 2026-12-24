from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.related_location import RelatedLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PointOfInterest(RelatedLocation):
    point_of_interest_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pointOfInterestExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
