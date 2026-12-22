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

    :ivar connection_monitoring_feeder_delivery: Delivery for Connection
        Protection Feeder Service.
    :ivar connection_monitoring_distributor_delivery: Delivery for
        Connection Protection Distributor i.e. Fetcher Service.
    """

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
