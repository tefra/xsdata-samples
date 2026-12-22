from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.direction_enum import DirectionEnum
from siri.models.extension_type import ExtensionType
from siri.models.multilingual_string import MultilingualString
from siri.models.reference_point_direction_enum import (
    ReferencePointDirectionEnum,
)

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class RoadsideReferencePoint:
    roadside_reference_point_identifier: str = field(
        metadata={
            "name": "roadsideReferencePointIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_length": 1024,
        }
    )
    administrative_area: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "administrativeArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    road_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "roadName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    road_number: str | None = field(
        default=None,
        metadata={
            "name": "roadNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            "max_length": 1024,
        },
    )
    direction_bound: DirectionEnum | None = field(
        default=None,
        metadata={
            "name": "directionBound",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    direction_relative: ReferencePointDirectionEnum | None = field(
        default=None,
        metadata={
            "name": "directionRelative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    distance_from_previous: float | None = field(
        default=None,
        metadata={
            "name": "distanceFromPrevious",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    distance_to_next: float | None = field(
        default=None,
        metadata={
            "name": "distanceToNext",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    elevated_road_section: bool | None = field(
        default=None,
        metadata={
            "name": "elevatedRoadSection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    roadside_reference_point_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "roadsideReferencePointDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    roadside_reference_point_distance: float | None = field(
        default=None,
        metadata={
            "name": "roadsideReferencePointDistance",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    roadside_reference_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "roadsideReferencePointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
