from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .access_mode_enumeration import AccessModeEnumeration
from .connection_certainty_enumeration import ConnectionCertaintyEnumeration
from .connection_ref_structure import ConnectionRefStructure
from .entity_in_version_structure import DataManagedObjectStructure
from .external_object_ref_structure import ExternalObjectRefStructure
from .multilingual_string import MultilingualString
from .notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from .private_code import PrivateCode

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InterchangeVersionStructure(DataManagedObjectStructure):
    """
    Type for INTERCHANGE.

    Attributes:
        name: Name of INTERCHANGE.
        description: Description of SCHEDULED STOP POINT feeding
            INTERCHANGE.
        private_code: DEPRECATED - use privateCodes. -v2.0
        external_interchange_ref: An alternative code that uniquely
            identifies the INTERCHANGE. Specifically for use in AVMS
            systems. For VDV compatibility. DEPRECATED - use
            privateCodes. -v2.0
        connection_ref: Reference to a CONNECTION Link over which the
            INTERCHANGE takes place.
        priority: Priority to assign to this INTERCHANGE.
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
        transfer_modes: ACCESS MODES by which the transfer can be made.
        notice_assignments: NOTICEs of an interchange.
    """

    class Meta:
        name = "Interchange_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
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
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    external_interchange_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalInterchangeRef",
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
    priority: int | None = field(
        default=None,
        metadata={
            "name": "Priority",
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
    transfer_modes: Sequence[AccessModeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "transferModes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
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
