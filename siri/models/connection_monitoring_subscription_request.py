from __future__ import annotations

from dataclasses import dataclass

from siri.models.connection_monitoring_subscription_request_structure import (
    ConnectionMonitoringSubscriptionRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringSubscriptionRequest(
    ConnectionMonitoringSubscriptionRequestStructure
):
    """
    Request for a subscription to Connection Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
