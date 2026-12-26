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

    choice: list[
        ProductionTimetableRequest1
        | EstimatedTimetableRequest1
        | StopTimetableRequest1
        | StopMonitoringMultipleRequest1
        | StopMonitoringRequest1
        | VehicleMonitoringRequest1
        | ConnectionTimetableRequest1
        | ConnectionMonitoringRequest1
        | GeneralMessageRequest1
        | FacilityMonitoringRequest1
        | SituationExchangeRequest1
        | ControlActionRequest1
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ProductionTimetableRequest",
                    "type": ProductionTimetableRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EstimatedTimetableRequest",
                    "type": EstimatedTimetableRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopTimetableRequest",
                    "type": StopTimetableRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopMonitoringMultipleRequest",
                    "type": StopMonitoringMultipleRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopMonitoringRequest",
                    "type": StopMonitoringRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "VehicleMonitoringRequest",
                    "type": VehicleMonitoringRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionTimetableRequest",
                    "type": ConnectionTimetableRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionMonitoringRequest",
                    "type": ConnectionMonitoringRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "GeneralMessageRequest",
                    "type": GeneralMessageRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FacilityMonitoringRequest",
                    "type": FacilityMonitoringRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SituationExchangeRequest",
                    "type": SituationExchangeRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ControlActionRequest",
                    "type": ControlActionRequest1,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
