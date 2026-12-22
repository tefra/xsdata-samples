from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.authenticated_request_structure import (
    AuthenticatedRequestStructure,
)
from siri.models.connection_monitoring_capabilities_request import (
    ConnectionMonitoringCapabilitiesRequest,
)
from siri.models.connection_timetable_capabilities_request import (
    ConnectionTimetableCapabilitiesRequest,
)
from siri.models.control_action_capabilities_request import (
    ControlActionCapabilitiesRequest,
)
from siri.models.estimated_timetable_capabilities_request import (
    EstimatedTimetableCapabilitiesRequest,
)
from siri.models.facility_monitoring_capabilities_request import (
    FacilityMonitoringCapabilitiesRequest,
)
from siri.models.general_message_capabilities_request import (
    GeneralMessageCapabilitiesRequest,
)
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.production_timetable_capabilities_request import (
    ProductionTimetableCapabilitiesRequest,
)
from siri.models.requestor_ref import RequestorRef
from siri.models.situation_exchange_capabilities_request import (
    SituationExchangeCapabilitiesRequest,
)
from siri.models.stop_monitoring_capabilities_request import (
    StopMonitoringCapabilitiesRequest,
)
from siri.models.stop_timetable_capabilities_request import (
    StopTimetableCapabilitiesRequest,
)
from siri.models.vehicle_monitoring_capabilities_request import (
    VehicleMonitoringCapabilitiesRequest,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilitiesRequestStructure(AuthenticatedRequestStructure):
    """
    Type for Requests for capabilities of the current system.

    :ivar address: Address to which response is to be sent. This may
        also be determined from RequestorRef and preconfigured data.
    :ivar requestor_ref:
    :ivar delegator_address: Address of original Consumer, i.e.
        requesting system to which delegating response is to be
        returned. (since SIRI 2.0)
    :ivar delegator_ref: Identifier of delegating system that originated
        message. (since SIRI 2.0)
    :ivar production_timetable_capabilities_request:
    :ivar estimated_timetable_capabilities_request:
    :ivar stop_timetable_capabilities_request:
    :ivar stop_monitoring_capabilities_request:
    :ivar vehicle_monitoring_capabilities_request:
    :ivar connection_timetable_capabilities_request:
    :ivar connection_monitoring_capabilities_request:
    :ivar general_message_capabilities_request:
    :ivar facility_monitoring_capabilities_request:
    :ivar situation_exchange_capabilities_request:
    :ivar control_action_capabilities_request:
    :ivar version:
    """

    address: str | None = field(
        default=None,
        metadata={
            "name": "Address",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    requestor_ref: RequestorRef = field(
        metadata={
            "name": "RequestorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    delegator_address: str | None = field(
        default=None,
        metadata={
            "name": "DelegatorAddress",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delegator_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "DelegatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    production_timetable_capabilities_request: (
        ProductionTimetableCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "ProductionTimetableCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_capabilities_request: (
        EstimatedTimetableCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "EstimatedTimetableCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_capabilities_request: (
        StopTimetableCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "StopTimetableCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_capabilities_request: (
        StopMonitoringCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "StopMonitoringCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_capabilities_request: (
        VehicleMonitoringCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "VehicleMonitoringCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_capabilities_request: (
        ConnectionTimetableCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionTimetableCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_capabilities_request: (
        ConnectionMonitoringCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionMonitoringCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_capabilities_request: (
        GeneralMessageCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "GeneralMessageCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_capabilities_request: (
        FacilityMonitoringCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "FacilityMonitoringCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_capabilities_request: (
        SituationExchangeCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "SituationExchangeCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_capabilities_request: (
        ControlActionCapabilitiesRequest | None
    ) = field(
        default=None,
        metadata={
            "name": "ControlActionCapabilitiesRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
