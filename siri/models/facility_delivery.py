from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_delivery_structure import FacilityDeliveryStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityDelivery(FacilityDeliveryStructure):
    """
    Returns the Facilities covered by a service.

    Answers a StopPointsRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
