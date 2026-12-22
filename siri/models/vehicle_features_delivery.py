from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_features_delivery_structure import (
    VehicleFeaturesDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleFeaturesDelivery(VehicleFeaturesDeliveryStructure):
    """
    Returns the Vehicle Features covered by a service.

    Answers a VehicleFeaturesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
