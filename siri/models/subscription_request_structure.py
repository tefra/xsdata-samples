from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_subscription_request_structure import (
    AbstractSubscriptionRequestStructure,
)
from siri.models.connection_monitoring_subscription_request import (
    ConnectionMonitoringSubscriptionRequest,
)
from siri.models.connection_timetable_subscription_request import (
    ConnectionTimetableSubscriptionRequest,
)
from siri.models.control_action_subscription_request import (
    ControlActionSubscriptionRequest,
)
from siri.models.estimated_timetable_subscription_request import (
    EstimatedTimetableSubscriptionRequest,
)
from siri.models.facility_monitoring_subscription_request import (
    FacilityMonitoringSubscriptionRequest,
)
from siri.models.general_message_subscription_request import (
    GeneralMessageSubscriptionRequest,
)
from siri.models.production_timetable_subscription_request import (
    ProductionTimetableSubscriptionRequest,
)
from siri.models.situation_exchange_subscription_request import (
    SituationExchangeSubscriptionRequest,
)
from siri.models.stop_monitoring_subscription_request import (
    StopMonitoringSubscriptionRequest,
)
from siri.models.stop_timetable_subscription_request import (
    StopTimetableSubscriptionRequest,
)
from siri.models.vehicle_monitoring_subscription_request import (
    VehicleMonitoringSubscriptionRequest,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionRequestStructure(AbstractSubscriptionRequestStructure):
    """
    Type for SIRI Subscription Request.
    """

    choice: list[
        ProductionTimetableSubscriptionRequest
        | EstimatedTimetableSubscriptionRequest
        | StopTimetableSubscriptionRequest
        | StopMonitoringSubscriptionRequest
        | VehicleMonitoringSubscriptionRequest
        | ConnectionTimetableSubscriptionRequest
        | ConnectionMonitoringSubscriptionRequest
        | GeneralMessageSubscriptionRequest
        | FacilityMonitoringSubscriptionRequest
        | SituationExchangeSubscriptionRequest
        | ControlActionSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ProductionTimetableSubscriptionRequest",
                    "type": ProductionTimetableSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EstimatedTimetableSubscriptionRequest",
                    "type": EstimatedTimetableSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopTimetableSubscriptionRequest",
                    "type": StopTimetableSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopMonitoringSubscriptionRequest",
                    "type": StopMonitoringSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "VehicleMonitoringSubscriptionRequest",
                    "type": VehicleMonitoringSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionTimetableSubscriptionRequest",
                    "type": ConnectionTimetableSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionMonitoringSubscriptionRequest",
                    "type": ConnectionMonitoringSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "GeneralMessageSubscriptionRequest",
                    "type": GeneralMessageSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FacilityMonitoringSubscriptionRequest",
                    "type": FacilityMonitoringSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SituationExchangeSubscriptionRequest",
                    "type": SituationExchangeSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ControlActionSubscriptionRequest",
                    "type": ControlActionSubscriptionRequest,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
