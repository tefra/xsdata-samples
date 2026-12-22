from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_monitoring_subscription_structure import (
    VehicleMonitoringSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringSubscriptionRequest(
    VehicleMonitoringSubscriptionStructure
):
    """
    Request for a subscription to the Vehicle Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
