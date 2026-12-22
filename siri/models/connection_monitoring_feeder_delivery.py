from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_monitoring_feeder_delivery_structure import (
    ConnectionMonitoringFeederDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringFeederDelivery(
    ConnectionMonitoringFeederDeliveryStructure
):
    """
    Feeder Delivery for Connection Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
