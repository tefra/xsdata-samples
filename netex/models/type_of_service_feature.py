from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_service_feature_value_structure import (
    TypeOfServiceFeatureValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfServiceFeature(TypeOfServiceFeatureValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
