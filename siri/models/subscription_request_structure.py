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

    production_timetable_subscription_request: list[
        ProductionTimetableSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "ProductionTimetableSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_subscription_request: list[
        EstimatedTimetableSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedTimetableSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_subscription_request: list[
        StopTimetableSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "StopTimetableSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_subscription_request: list[
        StopMonitoringSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_subscription_request: list[
        VehicleMonitoringSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMonitoringSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_subscription_request: list[
        ConnectionTimetableSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionTimetableSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_subscription_request: list[
        ConnectionMonitoringSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_subscription_request: list[
        GeneralMessageSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessageSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_subscription_request: list[
        FacilityMonitoringSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "FacilityMonitoringSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_subscription_request: list[
        SituationExchangeSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "SituationExchangeSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_subscription_request: list[
        ControlActionSubscriptionRequest
    ] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionSubscriptionRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
