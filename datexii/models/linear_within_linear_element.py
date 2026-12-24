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
class LinearWithinLinearElement:
    administrative_area_of_linear_section: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "administrativeAreaOfLinearSection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    direction_on_linear_section: DirectionEnum2 | None = field(
        default=None,
        metadata={
            "name": "directionOnLinearSection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    direction_relative_on_linear_section: LinearDirectionEnum2 | None = field(
        default=None,
        metadata={
            "name": "directionRelativeOnLinearSection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    height_grade_of_linear_section: HeightGradeEnum2 | None = field(
        default=None,
        metadata={
            "name": "heightGradeOfLinearSection",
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
    from_point: DistanceAlongLinearElement = field(
        metadata={
            "name": "fromPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    to_point: DistanceAlongLinearElement = field(
        metadata={
            "name": "toPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    linear_within_linear_element_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linearWithinLinearElementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
