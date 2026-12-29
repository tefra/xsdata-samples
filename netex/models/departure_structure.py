from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration, XmlTime

from .accessibility_assessment import AccessibilityAssessment
from .check_constraint import CheckConstraint
from .duty_part_ref import DutyPartRef
from .dynamic_stop_assignment import DynamicStopAssignment
from .dynamic_stop_assignment_ref import DynamicStopAssignmentRef
from .interchange_rules_rel_structure import InterchangeRulesRelStructure
from .journey_meeting_views_rel_structure import (
    JourneyMeetingViewsRelStructure,
)
from .journey_part_ref import JourneyPartRef
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .occupancy_view_rel_structure import OccupancyViewRelStructure
from .passenger_at_stop_times_rel_structure import (
    PassengerAtStopTimesRelStructure,
)
from .passenger_stop_assignment_ref import PassengerStopAssignmentRef
from .quay_assignment_view import QuayAssignmentView
from .service_journey_interchanges_rel_structure import (
    ServiceJourneyInterchangesRelStructure,
)
from .time_demand_type_ref import TimeDemandTypeRef
from .timeband_ref import TimebandRef
from .vehicle_journey_stop_assignment_ref import (
    VehicleJourneyStopAssignmentRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DepartureStructure:
    """
    Reorganisation of Passing times as Departure.

    Attributes:
        time: Timetabled departure time - Earliest time to depart.
        day_offset: Number of days of departure time after the starting
            day of the journey, if not same calendar day. Default is 0
            for same day.
        for_boarding: Whether boarding is allowed at the stop. Default
            is true.
        is_flexible: Whether use of stop is flexible, i.e. requires
            phoning to arrange. Must be a FLEXIBLE LINE. Default is
            false.
        wait_time: Timetabled waiting interval.
        journey_part_ref:
        journey_meetings: JOURNEY MEETINGs for visit.
        interchanges: INTERCHANGEs for visit.
        interchange_rules: INTERCHANGE RULEs for visit.
        time_demand_type_ref_or_timeband_ref:
        duty_part_ref:
        choice:
        dynamic_stop_assignment:
        accessibility_assessment:
        check_constraint:
        notice_assignments: NOTICEs of a CALL that apply only to the
            Arrival or departure.
        passenger_at_stop_times: Times by which passenger should be at
            stop for specific processes such as baggage checking,
            passport control and security - may be earlier than the
            departure time for departures, or later than arrival time
            for arrivals. +v2.0
        occupancies: OCCUPANCYs associated with this journey. +v2.0
    """

    time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "Time",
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
    for_boarding: bool | None = field(
        default=None,
        metadata={
            "name": "ForBoarding",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    is_flexible: bool | None = field(
        default=None,
        metadata={
            "name": "IsFlexible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "WaitTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_part_ref: JourneyPartRef | None = field(
        default=None,
        metadata={
            "name": "JourneyPartRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    journey_meetings: JourneyMeetingViewsRelStructure | None = field(
        default=None,
        metadata={
            "name": "journeyMeetings",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    interchanges: ServiceJourneyInterchangesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    interchange_rules: InterchangeRulesRelStructure | None = field(
        default=None,
        metadata={
            "name": "interchangeRules",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    time_demand_type_ref_or_timeband_ref: (
        TimeDemandTypeRef | TimebandRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TimeDemandTypeRef",
                    "type": TimeDemandTypeRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TimebandRef",
                    "type": TimebandRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    duty_part_ref: DutyPartRef | None = field(
        default=None,
        metadata={
            "name": "DutyPartRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice: (
        DynamicStopAssignmentRef
        | VehicleJourneyStopAssignmentRef
        | PassengerStopAssignmentRef
        | QuayAssignmentView
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DynamicStopAssignmentRef",
                    "type": DynamicStopAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyStopAssignmentRef",
                    "type": VehicleJourneyStopAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "PassengerStopAssignmentRef",
                    "type": PassengerStopAssignmentRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "QuayAssignmentView",
                    "type": QuayAssignmentView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    dynamic_stop_assignment: DynamicStopAssignment | None = field(
        default=None,
        metadata={
            "name": "DynamicStopAssignment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    accessibility_assessment: AccessibilityAssessment | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    check_constraint: CheckConstraint | None = field(
        default=None,
        metadata={
            "name": "CheckConstraint",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    notice_assignments: NoticeAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "noticeAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_at_stop_times: PassengerAtStopTimesRelStructure | None = field(
        default=None,
        metadata={
            "name": "passengerAtStopTimes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    occupancies: OccupancyViewRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
