from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_lane_type_enum_2 import AccessLaneTypeEnum2
from datexii.models.dimension_1 import Dimension1
from datexii.models.extension_type import ExtensionType
from datexii.models.operating_hours_1 import OperatingHours1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AccessLaneSpecific:
    sequence_number: int = field(
        metadata={
            "name": "sequenceNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    lane_type: AccessLaneTypeEnum2 = field(
        metadata={
            "name": "laneType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    max_dimension: Dimension1 | None = field(
        default=None,
        metadata={
            "name": "maxDimension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    entrance_open_time: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "entranceOpenTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    exit_open_time: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "exitOpenTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    access_lane_specific_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessLaneSpecificExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
