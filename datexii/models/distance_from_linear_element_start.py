from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.distance_along_linear_element import (
    DistanceAlongLinearElement,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class DistanceFromLinearElementStart(DistanceAlongLinearElement):
    distance_along: float = field(
        metadata={
            "name": "distanceAlong",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    distance_from_linear_element_start_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_distanceFromLinearElementStartExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
