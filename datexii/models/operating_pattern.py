from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.related_location import RelatedLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class OperatingPattern:
    related_location: list[RelatedLocation] = field(
        default_factory=list,
        metadata={
            "name": "relatedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    validity: OverallPeriod | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatingPatternExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern_index: int = field(
        metadata={
            "name": "operatingPatternIndex",
            "type": "Attribute",
        }
    )
