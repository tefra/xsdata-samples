from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_monitoring_delivery_structure import (
    FacilityMonitoringDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityMonitoringDelivery(FacilityMonitoringDeliveryStructure):
    """
    Delivery for Vehicle Monitoring Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
