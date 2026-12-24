from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.parking_occupancy_enum_2 import ParkingOccupancyEnum2
from datexii.models.parking_occupancy_trend_enum_2 import (
    ParkingOccupancyTrendEnum2,
)
from datexii.models.parking_vacant_spaces_enum_2 import (
    ParkingVacantSpacesEnum2,
)
from datexii.models.percentage_value import PercentageValue
from datexii.models.threshold_configuration import ThresholdConfiguration
from datexii.models.vehicle_count_and_rate import VehicleCountAndRate

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Occupancy:
    number_of_spaces_override: int | None = field(
        default=None,
        metadata={
            "name": "numberOfSpacesOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_vacant_spaces: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVacantSpaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_vacant_spaces_lower_than: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVacantSpacesLowerThan",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_vacant_spaces_higher_than: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVacantSpacesHigherThan",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_vacant_spaces_graded: ParkingVacantSpacesEnum2 | None = field(
        default=None,
        metadata={
            "name": "numberOfVacantSpacesGraded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_occupied_spaces: int | None = field(
        default=None,
        metadata={
            "name": "numberOfOccupiedSpaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_vehicles: int | None = field(
        default=None,
        metadata={
            "name": "numberOfVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy_graded: ParkingOccupancyEnum2 | None = field(
        default=None,
        metadata={
            "name": "occupancyGraded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy_trend: ParkingOccupancyTrendEnum2 | None = field(
        default=None,
        metadata={
            "name": "occupancyTrend",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    parking_not_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "parkingNotAllowed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    probability: PercentageValue | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    vehicle_count_and_rate: list[VehicleCountAndRate] = field(
        default_factory=list,
        metadata={
            "name": "vehicleCountAndRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    override_threshold_configuration: ThresholdConfiguration | None = field(
        default=None,
        metadata={
            "name": "overrideThresholdConfiguration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    occupancy_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_occupancyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
