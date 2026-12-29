from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .accountable_element_structure import AccountableElementStructure
from .duty_ref import DutyRef
from .timing_point_ref_structure import TimingPointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DutyPartVersionStructure(AccountableElementStructure):
    """
    Type for a DUTY PART.

    Attributes:
        driver_access_duration: Time for DRIVER to access DUTY PART.
        driver_return_duration: Time for DRIVER to return from DUTY
            PART.
        duty_ref:
        start_time: Start time.
        day_offset: Day offset for start time. Number of days after the
            current operating day for Duty y . Default is 0 for same
            day.
        end_time: End time.
        end_day_offset: Day offset for end time. Number of days after
            the starting departure time of the journey if not same
            calendar day as starting time. Default is 0 for same day.
        start_point_ref: TIMING POINT at which DUTY PART starts.
        end_point_ref: TIMING POINT at which DUTY PART starts.
    """

    class Meta:
        name = "DutyPart_VersionStructure"

    driver_access_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DriverAccessDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    driver_return_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DriverReturnDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    duty_ref: DutyRef | None = field(
        default=None,
        metadata={
            "name": "DutyRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    start_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    day_offset: int | None = field(
        default=None,
        metadata={
            "name": "DayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    end_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "EndDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    start_point_ref: TimingPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "StartPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_point_ref: TimingPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "EndPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
