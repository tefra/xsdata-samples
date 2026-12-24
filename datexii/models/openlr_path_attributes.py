from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_functional_road_class_enum_2 import (
    OpenlrFunctionalRoadClassEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrPathAttributes:
    openlr_lowest_frc_to_next_lrpoint: OpenlrFunctionalRoadClassEnum2 = field(
        metadata={
            "name": "openlrLowestFrcToNextLRPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_distance_to_next_lrpoint: int = field(
        metadata={
            "name": "openlrDistanceToNextLRPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_path_attributes_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrPathAttributesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
