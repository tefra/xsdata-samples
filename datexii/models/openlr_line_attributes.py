from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_form_of_way_enum_2 import OpenlrFormOfWayEnum2
from datexii.models.openlr_functional_road_class_enum_2 import (
    OpenlrFunctionalRoadClassEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrLineAttributes:
    openlr_functional_road_class: OpenlrFunctionalRoadClassEnum2 = field(
        metadata={
            "name": "openlrFunctionalRoadClass",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_form_of_way: OpenlrFormOfWayEnum2 = field(
        metadata={
            "name": "openlrFormOfWay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_bearing: int = field(
        metadata={
            "name": "openlrBearing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_inclusive": 0,
            "max_inclusive": 359,
        }
    )
    openlr_line_attributes_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrLineAttributesExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
