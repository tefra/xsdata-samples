from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.service_feature_ref_structure import (
    ServiceFeatureRefStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class LocalServiceGroupFeatureRefs:
    """
    :ivar feature_ref: Features of LOCAL SERVICE.
    """

    class Meta:
        global_type = False

    feature_ref: list[ServiceFeatureRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "FeatureRef",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
