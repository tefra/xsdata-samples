from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from siri.models.extension_type import ExtensionType
from siri.models.time_period_of_day import TimePeriodOfDay

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class TimePeriodByHour(TimePeriodOfDay):
    start_time_of_period: XmlTime = field(
        metadata={
            "name": "startTimeOfPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    end_time_of_period: XmlTime = field(
        metadata={
            "name": "endTimeOfPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    time_period_by_hour_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "timePeriodByHourExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
