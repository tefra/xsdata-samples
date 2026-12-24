from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.type_of_regulation import TypeOfRegulation

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class MinimumDistanceRestriction(TypeOfRegulation):
    value: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    minimum_distance_restriction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_minimumDistanceRestrictionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
