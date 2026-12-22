from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_monitoring_delivery import StopMonitoringDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringDeliveriesStructure:
    """
    Type for Deliveries for Stop Monitoring Service.

    Used in WSDL.

    :ivar stop_monitoring_delivery: Delivery for Stop Event service.
    """

    stop_monitoring_delivery: list[StopMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "StopMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
