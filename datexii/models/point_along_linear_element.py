from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.distance_along_linear_element import (
    DistanceAlongLinearElement,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.height_grade_enum_2 import HeightGradeEnum2
from datexii.models.linear_direction_enum_2 import LinearDirectionEnum2
from datexii.models.linear_element import LinearElement
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class PointAlongLinearElement:
    administrative_area_of_point: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "administrativeAreaOfPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    direction_at_point: DirectionEnum2 | None = field(
        default=None,
        metadata={
            "name": "directionAtPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    direction_relative_at_point: LinearDirectionEnum2 | None = field(
        default=None,
        metadata={
            "name": "directionRelativeAtPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    height_grade_of_point: HeightGradeEnum2 | None = field(
        default=None,
        metadata={
            "name": "heightGradeOfPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    linear_element: LinearElement = field(
        metadata={
            "name": "linearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    distance_along_linear_element: DistanceAlongLinearElement = field(
        metadata={
            "name": "distanceAlongLinearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    point_along_linear_element_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pointAlongLinearElementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
