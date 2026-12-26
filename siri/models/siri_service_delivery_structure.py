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
    """

    choice: list[
        IncludedSituationExchangeDelivery
        | ProductionTimetableDelivery
        | EstimatedTimetableDelivery
        | StopTimetableDelivery
        | StopMonitoringDelivery
        | VehicleMonitoringDelivery
        | ConnectionTimetableDelivery
        | ConnectionMonitoringFeederDelivery
        | ConnectionMonitoringDistributorDelivery
        | GeneralMessageDelivery
        | FacilityMonitoringDelivery
        | SituationExchangeDelivery
        | ControlActionDelivery
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "IncludedSituationExchangeDelivery",
                    "type": IncludedSituationExchangeDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ProductionTimetableDelivery",
                    "type": ProductionTimetableDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "EstimatedTimetableDelivery",
                    "type": EstimatedTimetableDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopTimetableDelivery",
                    "type": StopTimetableDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "StopMonitoringDelivery",
                    "type": StopMonitoringDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "VehicleMonitoringDelivery",
                    "type": VehicleMonitoringDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionTimetableDelivery",
                    "type": ConnectionTimetableDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionMonitoringFeederDelivery",
                    "type": ConnectionMonitoringFeederDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectionMonitoringDistributorDelivery",
                    "type": ConnectionMonitoringDistributorDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "GeneralMessageDelivery",
                    "type": GeneralMessageDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "FacilityMonitoringDelivery",
                    "type": FacilityMonitoringDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "SituationExchangeDelivery",
                    "type": SituationExchangeDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ControlActionDelivery",
                    "type": ControlActionDelivery,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
        },
    )
