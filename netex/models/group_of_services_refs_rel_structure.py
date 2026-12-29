from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .group_of_services_ref import GroupOfServicesRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfServicesRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list references to GROUP OF SERVICEs.
    """

    class Meta:
        name = "groupOfServicesRefs_RelStructure"

    group_of_services_ref: Sequence[GroupOfServicesRef] = field(
        default_factory=list,
        metadata={
            "name": "GroupOfServicesRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
