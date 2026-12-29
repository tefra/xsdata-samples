from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .type_of_service_feature_ref import TypeOfServiceFeatureRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfServiceFeatureRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to a TYPEs of SERVICE FEATURE.
    """

    class Meta:
        name = "typeOfServiceFeatureRefs_RelStructure"

    type_of_service_feature_ref: Sequence[TypeOfServiceFeatureRef] = field(
        default_factory=list,
        metadata={
            "name": "TypeOfServiceFeatureRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
