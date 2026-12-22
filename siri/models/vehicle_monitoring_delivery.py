from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_monitoring_delivery_structure import (
    VehicleMonitoringDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringDelivery(VehicleMonitoringDeliveryStructure):
    """
    Delivery for Vehicle Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
