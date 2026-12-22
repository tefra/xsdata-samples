from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.facility_monitoring_delivery import FacilityMonitoringDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringDeliveriesStructure:
    """
    Type for Deliveries for VEHICLE monitoring services Used in WSDL.

    :ivar facility_monitoring_delivery: Delivery for Vehicle Activity
        Service.
    """

    facility_monitoring_delivery: list[FacilityMonitoringDelivery] = field(
        default_factory=list,
        metadata={
            "name": "FacilityMonitoringDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
