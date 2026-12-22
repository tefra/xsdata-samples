from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_monitoring_delivery_structure import (
    StopMonitoringDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringDelivery(StopMonitoringDeliveryStructure):
    """
    Delivery for Stop Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
