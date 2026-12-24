from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class TimePeriodOfDay:
    start_time_of_period: XmlTime = field(
        metadata={
            "name": "startTimeOfPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    end_time_of_period: XmlTime = field(
        metadata={
            "name": "endTimeOfPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    time_period_of_day_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_timePeriodOfDayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
