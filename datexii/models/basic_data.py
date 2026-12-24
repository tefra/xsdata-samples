from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measurement_or_calculation_time import (
    MeasurementOrCalculationTime,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class BasicData:
    measurement_or_calculation_time: MeasurementOrCalculationTime | None = (
        field(
            default=None,
            metadata={
                "name": "measurementOrCalculationTime",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/roadTrafficData",
            },
        )
    )
    basic_data_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_basicDataExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
