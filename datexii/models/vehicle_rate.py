from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measurement_or_calculation_time import (
    MeasurementOrCalculationTime,
)
from datexii.models.vehicle_characteristics import VehicleCharacteristics
from datexii.models.vehicle_flow_value import VehicleFlowValue

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class VehicleRate:
    fill_rate: VehicleFlowValue | None = field(
        default=None,
        metadata={
            "name": "fillRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    exit_rate: VehicleFlowValue | None = field(
        default=None,
        metadata={
            "name": "exitRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    vehicle_flow_rate: VehicleFlowValue | None = field(
        default=None,
        metadata={
            "name": "vehicleFlowRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    measured_vehicles: VehicleCharacteristics | None = field(
        default=None,
        metadata={
            "name": "measuredVehicles",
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
    vehicle_rate_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleRateExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
