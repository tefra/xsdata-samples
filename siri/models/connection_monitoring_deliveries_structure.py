from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_monitoring_distributor_delivery import (
    ConnectionMonitoringDistributorDelivery,
)
from siri.models.connection_monitoring_feeder_delivery import (
    ConnectionMonitoringFeederDelivery,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringDeliveriesStructure:
    """
    Type for Deliveries for Connection Monitoring Service.

    Used in WSDL.
    """

    connection_monitoring_feeder_delivery_or_connection_monitoring_distributor_delivery: list[
        ConnectionMonitoringFeederDelivery
        | ConnectionMonitoringDistributorDelivery
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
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
            ),
            "min_occurs": 1,
        },
    )
