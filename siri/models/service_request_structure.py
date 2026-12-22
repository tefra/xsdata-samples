from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_monitoring_request_1 import (
    ConnectionMonitoringRequest1,
)
from siri.models.connection_timetable_request_1 import (
    ConnectionTimetableRequest1,
)
from siri.models.contextualised_request_structure import (
    ContextualisedRequestStructure,
)
from siri.models.control_action_request_1 import ControlActionRequest1
from siri.models.estimated_timetable_request_1 import (
    EstimatedTimetableRequest1,
)
from siri.models.facility_monitoring_request_1 import (
    FacilityMonitoringRequest1,
)
from siri.models.general_message_request_1 import GeneralMessageRequest1
from siri.models.production_timetable_request_1 import (
    ProductionTimetableRequest1,
)
from siri.models.situation_exchange_request_1 import SituationExchangeRequest1
from siri.models.stop_monitoring_multiple_request_1 import (
    StopMonitoringMultipleRequest1,
)
from siri.models.stop_monitoring_request_1 import StopMonitoringRequest1
from siri.models.stop_timetable_request_1 import StopTimetableRequest1
from siri.models.vehicle_monitoring_request_1 import VehicleMonitoringRequest1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceRequestStructure(ContextualisedRequestStructure):
    """
    SIRI Service Request.
    """

    production_timetable_request: list[ProductionTimetableRequest1] = field(
        default_factory=list,
        metadata={
            "name": "ProductionTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_request: list[EstimatedTimetableRequest1] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_request: list[StopTimetableRequest1] = field(
        default_factory=list,
        metadata={
            "name": "StopTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_multiple_request: list[StopMonitoringMultipleRequest1] = (
        field(
            default_factory=list,
            metadata={
                "name": "StopMonitoringMultipleRequest",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    stop_monitoring_request: list[StopMonitoringRequest1] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_request: list[VehicleMonitoringRequest1] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMonitoringRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_request: list[ConnectionTimetableRequest1] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_request: list[ConnectionMonitoringRequest1] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_request: list[GeneralMessageRequest1] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessageRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_request: list[FacilityMonitoringRequest1] = field(
        default_factory=list,
        metadata={
            "name": "FacilityMonitoringRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_request: list[SituationExchangeRequest1] = field(
        default_factory=list,
        metadata={
            "name": "SituationExchangeRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_request: list[ControlActionRequest1] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
