from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from .assignment_version_structure import AssignmentVersionStructure
from .day_type_ref import DayTypeRef
from .fare_day_type_ref import FareDayTypeRef
from .operating_day_ref import OperatingDayRef
from .operating_period_ref import OperatingPeriodRef
from .service_calendar_ref import ServiceCalendarRef
from .timeband_ref import TimebandRef
from .uic_operating_period_ref import UicOperatingPeriodRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DayTypeAssignmentVersionStructure(AssignmentVersionStructure):
    """
    Type for a DAY TYPE ASSIGNMENT.

    Attributes:
        service_calendar_ref: Reference to parent Calendar. If given by
            context does not need to be given.
        choice:
        day_type_ref:
        timeband_ref:
        is_available: Whether available on assigned day
    """

    class Meta:
        name = "DayTypeAssignment_VersionStructure"

    service_calendar_ref: ServiceCalendarRef | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendarRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice: (
        UicOperatingPeriodRef | OperatingPeriodRef | OperatingDayRef | XmlDate
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "UicOperatingPeriodRef",
                    "type": UicOperatingPeriodRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatingPeriodRef",
                    "type": OperatingPeriodRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatingDayRef",
                    "type": OperatingDayRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Date",
                    "type": XmlDate,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    day_type_ref: FareDayTypeRef | DayTypeRef = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareDayTypeRef",
                    "type": FareDayTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DayTypeRef",
                    "type": DayTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    timeband_ref: Sequence[TimebandRef] = field(
        default_factory=list,
        metadata={
            "name": "TimebandRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "max_occurs": 5,
        },
    )
    is_available: bool | None = field(
        default=None,
        metadata={
            "name": "isAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
