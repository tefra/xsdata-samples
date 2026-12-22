from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_features_discovery_request_structure import (
    ServiceFeaturesDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceFeaturesRequest(ServiceFeaturesDiscoveryRequestStructure):
    """
    Requests a list of the Service Features covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
