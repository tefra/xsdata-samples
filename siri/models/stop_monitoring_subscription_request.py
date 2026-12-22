from __future__ import annotations

from dataclasses import dataclass

from siri.models.stop_monitoring_subscription_structure import (
    StopMonitoringSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringSubscriptionRequest(StopMonitoringSubscriptionStructure):
    """
    Request for a subscription to Stop Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
