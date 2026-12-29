from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_ref import DeckRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of DECKs.
    """

    class Meta:
        name = "deckRefs_RelStructure"

    deck_ref: Sequence[DeckRef] = field(
        default_factory=list,
        metadata={
            "name": "DeckRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
