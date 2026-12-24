from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.distance_along_linear_element import (
    DistanceAlongLinearElement,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PercentageDistanceAlongLinearElement(DistanceAlongLinearElement):
    percentage_distance_along: float = field(
        metadata={
            "name": "percentageDistanceAlong",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    percentage_distance_along_linear_element_extension: (
        ExtensionType | None
    ) = field(
        default=None,
        metadata={
            "name": "_percentageDistanceAlongLinearElementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
