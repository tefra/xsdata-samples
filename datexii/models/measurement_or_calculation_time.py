from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.period import Period
from datexii.models.time_meaning_enum_2 import TimeMeaningEnum2
from datexii.models.time_precision_enum_1 import TimePrecisionEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class MeasurementOrCalculationTime:
    time_meaning: TimeMeaningEnum2 | None = field(
        default=None,
        metadata={
            "name": "timeMeaning",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    time_value: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "timeValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    period: Period | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    measurement_or_calculation_time_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_measurementOrCalculationTimeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )
    time_precision: TimePrecisionEnum1 | None = field(
        default=None,
        metadata={
            "name": "timePrecision",
            "type": "Attribute",
        },
    )
