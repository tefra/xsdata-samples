from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .blacklist_ref import BlacklistRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BlacklistRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of BLACKLISTs.
    """

    class Meta:
        name = "blacklistRefs_RelStructure"

    blacklist_ref: Sequence[BlacklistRef] = field(
        default_factory=list,
        metadata={
            "name": "BlacklistRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
