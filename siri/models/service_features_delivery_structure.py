from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.service_feature import ServiceFeature

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceFeaturesDeliveryStructure(AbstractDiscoveryDeliveryStructure):
    """
    Type for Response with SERVICE FEATUREs available to make requests.

    :ivar service_feature:
    :ivar version: Version number of response. Fixed.
    """

    service_feature: list[ServiceFeature] = field(
        default_factory=list,
        metadata={
            "name": "ServiceFeature",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
