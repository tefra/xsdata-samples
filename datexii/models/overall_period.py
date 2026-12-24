from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.period import Period

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class OverallPeriod:
    overall_start_time: XmlDateTime = field(
        metadata={
            "name": "overallStartTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    overall_end_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "overallEndTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    valid_period: list[Period] = field(
        default_factory=list,
        metadata={
            "name": "validPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    exception_period: list[Period] = field(
        default_factory=list,
        metadata={
            "name": "exceptionPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    overall_period_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_overallPeriodExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
