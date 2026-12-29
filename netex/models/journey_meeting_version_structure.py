from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlTime

from .connecting_journey_view import ConnectingJourneyView
from .connection_ref_structure import ConnectionRefStructure
from .dated_special_service_ref import DatedSpecialServiceRef
from .dated_vehicle_journey_ref import DatedVehicleJourneyRef
from .dead_run_ref import DeadRunRef
from .entity_in_version_structure import DataManagedObjectStructure
from .flexible_line_ref import FlexibleLineRef
from .journey_ref_structure import JourneyRefStructure
from .line_derived_view_structure import LineDerivedViewStructure
from .line_ref import LineRef
from .multilingual_string import MultilingualString
from .normal_dated_vehicle_journey_ref import NormalDatedVehicleJourneyRef
from .point_in_journey_pattern_ref_structure import (
    PointInJourneyPatternRefStructure,
)
from .reason_for_meeting_enumeration import ReasonForMeetingEnumeration
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .service_journey_ref import ServiceJourneyRef
from .service_journey_ref_structure import ServiceJourneyRefStructure
from .single_journey_ref import SingleJourneyRef
from .special_service_ref import SpecialServiceRef
from .stop_point_in_journey_pattern_ref_structure import (
    StopPointInJourneyPatternRefStructure,
)
from .template_service_journey_ref import TemplateServiceJourneyRef
from .vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyMeetingVersionStructure(DataManagedObjectStructure):
    """
    Type for JOURNEY MEETING.

    Attributes:
        name: Name of Journey meeting.
        at_stop_point_ref: SCHEDULED STOP POINT at which JOURNEY MEETING
            takes place.
        choice:
        description: Description of JOURNEY MEETING.
        earliest_time: Earliest time for JOURNEY MEETING.
        earliest_time_day_offset: Earliest time Day Offset from start of
            FROM JOURNEY.
        latest_time: Latest time for JOURNEY MEETING.
        latest_time_day_offset: Latest time Day Offset from start of
            FROM JOURNEY.
        reason: Reason for JOURNEY MEETING.
        connection_ref: Reference to CONNECTION at which JOURNEY MEETING
            takes place.
        connecting_stop_point_ref: SCHEDULED STOP POINT to which JOURNEY
            MEETING connects if different from current stop interchange.
        connecting_stop_point_name: Name of CONNECTING STOP POINT.
        choice_1:
        flexible_line_ref_or_line_ref_or_connecting_line_view:
    """

    class Meta:
        name = "JourneyMeeting_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    at_stop_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "AtStopPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice: Sequence[
        JourneyMeetingVersionStructure.FromJourneyRef
        | JourneyMeetingVersionStructure.ToJourneyRef
        | JourneyMeetingVersionStructure.FromPointInJourneyPatternRef
        | JourneyMeetingVersionStructure.ToPointInJourneyPatternRef
        | JourneyMeetingVersionStructure.FromServiceJourneyRef
        | JourneyMeetingVersionStructure.ToServiceJourneyRef
        | JourneyMeetingVersionStructure.FromStopPointInJourneyPatternRef
        | JourneyMeetingVersionStructure.ToStopPointInJourneyPatternRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FromJourneyRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.FromJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToJourneyRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.ToJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FromPointInJourneyPatternRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.FromPointInJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToPointInJourneyPatternRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.ToPointInJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FromServiceJourneyRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.FromServiceJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToServiceJourneyRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.ToServiceJourneyRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FromStopPointInJourneyPatternRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.FromStopPointInJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToStopPointInJourneyPatternRef",
                    "type": ForwardRef(
                        "JourneyMeetingVersionStructure.ToStopPointInJourneyPatternRef"
                    ),
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 2,
            "max_occurs": 4,
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EarliestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_time_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "EarliestTimeDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    latest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "LatestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    latest_time_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "LatestTimeDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    reason: ReasonForMeetingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Reason",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    connection_ref: ConnectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "ConnectionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    connecting_stop_point_ref: Sequence[ScheduledStopPointRefStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "ConnectingStopPointRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    connecting_stop_point_name: Sequence[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "ConnectingStopPointName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    choice_1: (
        SingleJourneyRef
        | NormalDatedVehicleJourneyRef
        | DatedVehicleJourneyRef
        | DatedSpecialServiceRef
        | SpecialServiceRef
        | TemplateServiceJourneyRef
        | ServiceJourneyRef
        | DeadRunRef
        | VehicleJourneyRef
        | ConnectingJourneyView
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SingleJourneyRef",
                    "type": SingleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "NormalDatedVehicleJourneyRef",
                    "type": NormalDatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": DatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DatedSpecialServiceRef",
                    "type": DatedSpecialServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SpecialServiceRef",
                    "type": SpecialServiceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TemplateServiceJourneyRef",
                    "type": TemplateServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ServiceJourneyRef",
                    "type": ServiceJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "DeadRunRef",
                    "type": DeadRunRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ConnectingJourneyView",
                    "type": ConnectingJourneyView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    flexible_line_ref_or_line_ref_or_connecting_line_view: (
        FlexibleLineRef | LineRef | LineDerivedViewStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FlexibleLineRef",
                    "type": FlexibleLineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "LineRef",
                    "type": LineRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ConnectingLineView",
                    "type": LineDerivedViewStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class FromJourneyRef(JourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToJourneyRef(JourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class FromPointInJourneyPatternRef(PointInJourneyPatternRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToPointInJourneyPatternRef(PointInJourneyPatternRefStructure):
        pass

    @dataclass(kw_only=True)
    class FromServiceJourneyRef(ServiceJourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class ToServiceJourneyRef(ServiceJourneyRefStructure):
        pass

    @dataclass(kw_only=True)
    class FromStopPointInJourneyPatternRef(
        StopPointInJourneyPatternRefStructure
    ):
        pass

    @dataclass(kw_only=True)
    class ToStopPointInJourneyPatternRef(
        StopPointInJourneyPatternRefStructure
    ):
        pass
