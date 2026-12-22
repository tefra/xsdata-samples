from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_monitoring_distributor_delivery_structure import (
    ConnectionMonitoringDistributorDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringDistributorDelivery(
    ConnectionMonitoringDistributorDeliveryStructure
):
    """
    Distributor Delivery for Connection Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
