from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_features_delivery_structure import (
    ServiceFeaturesDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceFeaturesDelivery(ServiceFeaturesDeliveryStructure):
    """
    Returns the SERVICE FEATUREs covered by a service.

    Answers a ServiceFeaturesRequest.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
