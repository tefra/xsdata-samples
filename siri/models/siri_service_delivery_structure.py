from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_monitoring_distributor_delivery import (
    ConnectionMonitoringDistributorDelivery,
)
from siri.models.connection_monitoring_feeder_delivery import (
    ConnectionMonitoringFeederDelivery,
)
from siri.models.connection_timetable_delivery import (
    ConnectionTimetableDelivery,
)
from siri.models.control_action_delivery import ControlActionDelivery
from siri.models.estimated_timetable_delivery import EstimatedTimetableDelivery
from siri.models.facility_monitoring_delivery import FacilityMonitoringDelivery
from siri.models.general_message_delivery import GeneralMessageDelivery
from siri.models.included_situation_exchange_delivery import (
    IncludedSituationExchangeDelivery,
)
from siri.models.production_timetable_delivery import (
    ProductionTimetableDelivery,
)
from siri.models.situation_exchange_delivery import SituationExchangeDelivery
from siri.models.stop_monitoring_delivery import StopMonitoringDelivery
from siri.models.stop_timetable_delivery import StopTimetableDelivery
from siri.models.vehicle_monitoring_delivery import VehicleMonitoringDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SiriServiceDeliveryStructure:
    """
    Type for a SIRI SIRI Functional Service Delivery types.Used for WSDL.

    :ivar included_situation_exchange_delivery:
    :ivar production_timetable_delivery:
    :ivar estimated_timetable_delivery:
    :ivar stop_timetable_delivery:
    :ivar stop_monitoring_delivery: Delivery for Stop Event service.
    :ivar vehicle_monitoring_delivery: Delivery for Vehicle Activity
        Service.
    :ivar connection_timetable_delivery:
    :ivar connection_monitoring_feeder_delivery: Delivery for Connection
        Protection Fetcher Service.
    :ivar connection_monitoring_distributor_delivery: Delivery for
        Connection Protection Fetcher Service.
    :ivar general_message_delivery: Delivery for general Message
        service.
    :ivar facility_monitoring_delivery:
    :ivar situation_exchange_delivery:
    :ivar control_action_delivery:
    """

    included_situation_exchange_delivery: list[
        IncludedSituationExchangeDelivery
    ] = field(
        default_factory=list,
        metadata={
            "name": "IncludedSituationExchangeDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    production_timetable_delivery: list[ProductionTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ProductionTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    estimated_timetable_delivery: list[EstimatedTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "EstimatedTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_timetable_delivery: list[StopTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "StopTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_monitoring_delivery: list[StopMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_monitoring_delivery: list[VehicleMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_timetable_delivery: list[ConnectionTimetableDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionTimetableDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_feeder_delivery: list[
        ConnectionMonitoringFeederDelivery
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringFeederDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_monitoring_distributor_delivery: list[
        ConnectionMonitoringDistributorDelivery
    ] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionMonitoringDistributorDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_message_delivery: list[GeneralMessageDelivery] = field(
        default_factory=list,
        metadata={
            "name": "GeneralMessageDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    facility_monitoring_delivery: list[FacilityMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "FacilityMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_exchange_delivery: list[SituationExchangeDelivery] = field(
        default_factory=list,
        metadata={
            "name": "SituationExchangeDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    control_action_delivery: list[ControlActionDelivery] = field(
        default_factory=list,
        metadata={
            "name": "ControlActionDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
