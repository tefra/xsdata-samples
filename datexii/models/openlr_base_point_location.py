from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_last_location_reference_point import (
    OpenlrLastLocationReferencePoint,
)
from datexii.models.openlr_location_reference_point import (
    OpenlrLocationReferencePoint,
)
from datexii.models.openlr_offsets import OpenlrOffsets
from datexii.models.openlr_orientation_enum_2 import OpenlrOrientationEnum2
from datexii.models.openlr_point_location_reference import (
    OpenlrPointLocationReference,
)
from datexii.models.openlr_side_of_road_enum_2 import OpenlrSideOfRoadEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrBasePointLocation(OpenlrPointLocationReference):
    openlr_side_of_road: OpenlrSideOfRoadEnum2 = field(
        metadata={
            "name": "openlrSideOfRoad",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_orientation: OpenlrOrientationEnum2 = field(
        metadata={
            "name": "openlrOrientation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_location_reference_point: OpenlrLocationReferencePoint = field(
        metadata={
            "name": "openlrLocationReferencePoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_last_location_reference_point: OpenlrLastLocationReferencePoint = (
        field(
            metadata={
                "name": "openlrLastLocationReferencePoint",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            }
        )
    )
    openlr_offsets: OpenlrOffsets | None = field(
        default=None,
        metadata={
            "name": "openlrOffsets",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    openlr_base_point_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrBasePointLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
