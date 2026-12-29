from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .type_of_feature_ref import TypeOfFeatureRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FeatureTypeRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of TYPEs OF FEATURE.

    Attributes:
        type_of_feature_ref: Reference to a TYPE OF FEATURE.
    """

    class Meta:
        name = "featureTypeRefs_RelStructure"

    type_of_feature_ref: Sequence[TypeOfFeatureRef] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfFeatureRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
