from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_feature_value_structure import TypeOfFeatureValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFeature(TypeOfFeatureValueStructure):
    """
    TYPE OF FEATURE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
