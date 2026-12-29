from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_navigation_path_ref import DeckNavigationPathRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckNavigationPathRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to a DECK NAVIGATION PATH.
    """

    class Meta:
        name = "deckNavigationPathRefs_RelStructure"

    deck_navigation_path_ref: Sequence[DeckNavigationPathRef] = field(
        default_factory=list,
        metadata={
            "name": "DeckNavigationPathRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
