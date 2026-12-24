from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measurement_or_calculation_time import (
    MeasurementOrCalculationTime,
)
from datexii.models.occupancy_change_value import OccupancyChangeValue
from datexii.models.vehicle_characteristics import VehicleCharacteristics
from datexii.models.vehicle_count_value import VehicleCountValue

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class VehicleCountWithinInterval:
    measurement_interval: float | None = field(
        default=None,
        metadata={
            "name": "measurementInterval",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_incoming_vehicles: VehicleCountValue | None = field(
        default=None,
        metadata={
            "name": "numberOfIncomingVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    number_of_outgoing_vehicles: VehicleCountValue | None = field(
        default=None,
        metadata={
            "name": "numberOfOutgoingVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    change_of_occupied_spaces: OccupancyChangeValue | None = field(
        default=None,
        metadata={
            "name": "changeOfOccupiedSpaces",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    counted_vehicles: VehicleCharacteristics | None = field(
        default=None,
        metadata={
            "name": "countedVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    measurement_or_calculation_time: MeasurementOrCalculationTime | None = (
        field(
            default=None,
            metadata={
                "name": "measurementOrCalculationTime",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/parking",
            },
        )
    )
    vehicle_count_within_interval_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleCountWithinIntervalExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
