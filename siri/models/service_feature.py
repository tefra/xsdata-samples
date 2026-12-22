from __future__ import annotations

from dataclasses import dataclass

from siri.models.service_feature_structure import ServiceFeatureStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceFeature(ServiceFeatureStructure):
    """
    Service Feature description.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
