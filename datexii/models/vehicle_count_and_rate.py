from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_object_versioned_reference_3 import (
    FacilityObjectVersionedReference3,
)
from datexii.models.measurement_or_calculation_time import (
    MeasurementOrCalculationTime,
)
from datexii.models.measurement_site_versioned_reference_2 import (
    MeasurementSiteVersionedReference2,
)
from datexii.models.vehicle_count_within_interval import (
    VehicleCountWithinInterval,
)
from datexii.models.vehicle_rate import VehicleRate

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class VehicleCountAndRate:
    measurement_site_reference: MeasurementSiteVersionedReference2 | None = (
        field(
            default=None,
            metadata={
                "name": "measurementSiteReference",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/parking",
            },
        )
    )
    measured_value_index: int | None = field(
        default=None,
        metadata={
            "name": "measuredValueIndex",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    dedicated_access: FacilityObjectVersionedReference3 | None = field(
        default=None,
        metadata={
            "name": "dedicatedAccess",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    last_calibration: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastCalibration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    covering_petrol_station_area: bool | None = field(
        default=None,
        metadata={
            "name": "coveringPetrolStationArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    vehicle_count_within_interval: list[VehicleCountWithinInterval] = field(
        default_factory=list,
        metadata={
            "name": "vehicleCountWithinInterval",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    vehicle_rate: list[VehicleRate] = field(
        default_factory=list,
        metadata={
            "name": "vehicleRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    measurement_time_default: MeasurementOrCalculationTime | None = field(
        default=None,
        metadata={
            "name": "measurementTimeDefault",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    vehicle_count_and_rate_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleCountAndRateExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
