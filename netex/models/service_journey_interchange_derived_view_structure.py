from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .connecting_journey_view import ConnectingJourneyView
from .connecting_service_journey_view import ConnectingServiceJourneyView
from .connection_certainty_enumeration import ConnectionCertaintyEnumeration
from .derived_view_structure import DerivedViewStructure
from .journey_ref_structure import JourneyRefStructure
from .line_derived_view_structure import LineDerivedViewStructure
from .multilingual_string import MultilingualString
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .service_journey_interchange_ref import ServiceJourneyInterchangeRef
from .service_journey_ref_structure import ServiceJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceJourneyInterchangeDerivedViewStructure(DerivedViewStructure):
    """
    Type for SERVICE JOURNEY INTERCHANGE VIEW.

    Attributes:
        service_journey_interchange_ref:
        description: Description of SCHEDULED STOP POINT feeding
            INTERCHANGE.
        stay_seated: Whether the passenger can remain in vehicle (i.e.
            block linking). Default is false: the passenger must change
            vehicles for this INTERCHANGE. Default is false.
        cross_border: Whether INTERCHANGE involves crossing an
            international border. Default is false.
        planned: Whether INTERCHANGE is planned in a timetable. Default
            is true.
        guaranteed: Whether INTERCHANGE is guaranteed. Default is false.
        advertised: Whether INTERCHANGE is advertised as an interchange.
            Default is true.
        controlled: Whether INTERCHANGE is controlled in real-time.
            Default is true.
        connection_certainty: Nature of guarantee to connection.
        notice_assignments: NOTICEs of an interchange.
        choice:
        connecting_line_view: Simplified view of connecting LINE.
        standard_wait_time: Standard wait time for INTERCHANGE.
        maximum_wait_time: Maximum wait time for INTERCHANGE.
        maximum_automatic_wait_time: Maximum automatic wait time for
            INTERCHANGE.
        standard_transfer_time: Standard transfer duration for
            INTERCHANGE.
        minimum_transfer_time: Maximum transfer duration for
            INTERCHANGE.
        maximum_transfer_time: Maximum transfer duration for
            INTERCHANGE.
        control_centre_notify_threshold: Interval before CONTROL CENTRE
            should be notified associated with SERVICE JOURNEY
            INTERCHANGE.
    """

    class Meta:
        name = "ServiceJourneyInterchange_DerivedViewStructure"

    service_journey_interchange_ref: ServiceJourneyInterchangeRef | None = (
        field(
            default=None,
            metadata={
                "name": "ServiceJourneyInterchangeRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    stay_seated: bool | None = field(
        default=None,
        metadata={
            "name": "StaySeated",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    cross_border: bool | None = field(
        default=None,
        metadata={
            "name": "CrossBorder",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    planned: bool | None = field(
        default=None,
        metadata={
            "name": "Planned",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    guaranteed: bool | None = field(
        default=None,
        metadata={
            "name": "Guaranteed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    advertised: bool | None = field(
        default=None,
        metadata={
            "name": "Advertised",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    controlled: bool | None = field(
        default=None,
        metadata={
            "name": "Controlled",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    connection_certainty: ConnectionCertaintyEnumeration | None = field(
        default=None,
        metadata={
            "name": "ConnectionCertainty",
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
    choice: (
        JourneyRefStructure
        | ConnectingJourneyView
        | ServiceJourneyRefStructure
        | ConnectingServiceJourneyView
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ConnectingJourneyRef",
                    "type": JourneyRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ConnectingJourneyView",
                    "type": ConnectingJourneyView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ConnectingServiceJourneyRef",
                    "type": ServiceJourneyRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ConnectingServiceJourneyView",
                    "type": ConnectingServiceJourneyView,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    connecting_line_view: LineDerivedViewStructure | None = field(
        default=None,
        metadata={
            "name": "ConnectingLineView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    standard_wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "StandardWaitTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumWaitTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_automatic_wait_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumAutomaticWaitTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    standard_transfer_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "StandardTransferTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_transfer_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumTransferTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_transfer_time: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumTransferTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    control_centre_notify_threshold: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ControlCentreNotifyThreshold",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
