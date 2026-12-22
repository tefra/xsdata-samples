from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.vehicle_monitoring_delivery import VehicleMonitoringDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringDeliveriesStructure:
    """
    Type for Deliveries for VEHICLE monitoring services Used in WSDL.

    :ivar vehicle_monitoring_delivery: Delivery for Vehicle Moniroting
        Service.
    """

    vehicle_monitoring_delivery: list[VehicleMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
