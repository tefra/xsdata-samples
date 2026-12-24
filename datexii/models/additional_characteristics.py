from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.assignment import Assignment
from datexii.models.dedicated_access import DedicatedAccess
from datexii.models.dimension_1 import Dimension1
from datexii.models.extension_type import ExtensionType
from datexii.models.parking_mode_enum_2 import ParkingModeEnum2
from datexii.models.parking_space_convenience_enum_2 import (
    ParkingSpaceConvenienceEnum2,
)
from datexii.models.parking_space_occupancy_detection_enum_2 import (
    ParkingSpaceOccupancyDetectionEnum2,
)
from datexii.models.parking_structural_characteristics_enum_2 import (
    ParkingStructuralCharacteristicsEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class AdditionalCharacteristics:
    floor: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        },
    )
    weight_limit: float | None = field(
        default=None,
        metadata={
            "name": "weightLimit",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    additional_convenience: list[ParkingSpaceConvenienceEnum2] = field(
        default_factory=list,
        metadata={
            "name": "additionalConvenience",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    structural_characteristics: list[ParkingStructuralCharacteristicsEnum2] = (
        field(
            default_factory=list,
            metadata={
                "name": "structuralCharacteristics",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/parking",
            },
        )
    )
    parking_mode: ParkingModeEnum2 | None = field(
        default=None,
        metadata={
            "name": "parkingMode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy_detection: ParkingSpaceOccupancyDetectionEnum2 | None = field(
        default=None,
        metadata={
            "name": "occupancyDetection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    temporarily_parking: bool | None = field(
        default=None,
        metadata={
            "name": "temporarilyParking",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    distance_from_primary_road: int | None = field(
        default=None,
        metadata={
            "name": "distanceFromPrimaryRoad",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    assignment: list[Assignment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    dedicated_access: list[DedicatedAccess] = field(
        default_factory=list,
        metadata={
            "name": "dedicatedAccess",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    total_dimension: Dimension1 | None = field(
        default=None,
        metadata={
            "name": "totalDimension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    minimum_parking_space_dimension: Dimension1 | None = field(
        default=None,
        metadata={
            "name": "minimumParkingSpaceDimension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    maximum_parking_space_dimension: Dimension1 | None = field(
        default=None,
        metadata={
            "name": "maximumParkingSpaceDimension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    additional_characteristics_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_additionalCharacteristicsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
