from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from datexii.models.assigned_right_time_relative import (
    AssignedRightTimeRelative,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class TimesOfDay(AssignedRightTimeRelative):
    earliest_start: XmlTime | None = field(
        default=None,
        metadata={
            "name": "earliestStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    latest_start: XmlTime | None = field(
        default=None,
        metadata={
            "name": "latestStart",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    earliest_end: XmlTime | None = field(
        default=None,
        metadata={
            "name": "earliestEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    latest_end: XmlTime | None = field(
        default=None,
        metadata={
            "name": "latestEnd",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    times_of_day_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_timesOfDayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
