from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .site_structure_ref import SiteStructureRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteStructureRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a collection of one or more SITE STRUCTUREs.
    """

    class Meta:
        name = "siteStructureRefs_RelStructure"

    site_structure_ref: Sequence[SiteStructureRef] = field(
        default_factory=list,
        metadata={
            "name": "SiteStructureRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
