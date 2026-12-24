from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.axle_characteristics import AxleCharacteristics
from datexii.models.computation_method_enum_2 import ComputationMethodEnum2
from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.lane import Lane
from datexii.models.measured_or_derived_data_type_enum_2 import (
    MeasuredOrDerivedDataTypeEnum2,
)
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementSpecificCharacteristics:
    accuracy: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    computation_method: ComputationMethodEnum2 | None = field(
        default=None,
        metadata={
            "name": "computationMethod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    default_measurement_height: float | None = field(
        default=None,
        metadata={
            "name": "defaultMeasurementHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_side: DirectionEnum2 | None = field(
        default=None,
        metadata={
            "name": "measurementSide",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    period: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    smoothing_factor: float | None = field(
        default=None,
        metadata={
            "name": "smoothingFactor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    specific_measurement_value_type: MeasuredOrDerivedDataTypeEnum2 = field(
        metadata={
            "name": "specificMeasurementValueType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    specific_vehicle_characteristics: VehicleCharacteristics | None = field(
        default=None,
        metadata={
            "name": "specificVehicleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    specific_lane: list[Lane] = field(
        default_factory=list,
        metadata={
            "name": "specificLane",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    axle_characteristics: AxleCharacteristics | None = field(
        default=None,
        metadata={
            "name": "axleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_specific_characteristics_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_measurementSpecificCharacteristicsExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            },
        )
    )
