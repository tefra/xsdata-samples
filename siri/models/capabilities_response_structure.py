from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_monitoring_capabilities_response import (
    ConnectionMonitoringCapabilitiesResponse,
)
from siri.models.connection_timetable_capabilities_response import (
    ConnectionTimetableCapabilitiesResponse,
)
from siri.models.control_action_capabilities_response import (
    ControlActionCapabilitiesResponse,
)
from siri.models.estimated_timetable_capabilities_response import (
    EstimatedTimetableCapabilitiesResponse,
)
from siri.models.facility_monitoring_capabilities_response import (
    FacilityMonitoringCapabilitiesResponse,
)
from siri.models.general_message_capabilities_response import (
    GeneralMessageCapabilitiesResponse,
)
from siri.models.producer_response_structure import ProducerResponseStructure
from siri.models.production_timetable_capabilities_response import (
    ProductionTimetableCapabilitiesResponse,
)
from siri.models.situation_exchange_capabilities_response import (
    SituationExchangeCapabilitiesResponse,
)
from siri.models.stop_monitoring_capabilities_response import (
    StopMonitoringCapabilitiesResponse,
)
from siri.models.stop_timetable_capabilities_response import (
    StopTimetableCapabilitiesResponse,
)
from siri.models.vehicle_monitoring_capabilities_response import (
    VehicleMonitoringCapabilitiesResponse,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CapabilitiesResponseStructure(ProducerResponseStructure):
    """
    Type for the capabilities of an implementation.
    """

    production_timetable_capabilities_response: (
        ProductionTimetableCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "ProductionTimetableCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_capabilities_response: (
        EstimatedTimetableCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "EstimatedTimetableCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_capabilities_response: (
        StopTimetableCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "StopTimetableCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_capabilities_response: (
        StopMonitoringCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "StopMonitoringCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_capabilities_response: (
        VehicleMonitoringCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "VehicleMonitoringCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_capabilities_response: (
        ConnectionTimetableCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionTimetableCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_capabilities_response: (
        ConnectionMonitoringCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionMonitoringCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_capabilities_response: (
        GeneralMessageCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "GeneralMessageCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_capabilities_response: (
        FacilityMonitoringCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "FacilityMonitoringCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_capabilities_response: (
        SituationExchangeCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "SituationExchangeCapabilitiesResponse",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_capabilities_response: (
        ControlActionCapabilitiesResponse | None
    ) = field(
        default=None,
        metadata={
            "name": "ControlActionCapabilitiesResponse",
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
