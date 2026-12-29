from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .deck_entrance_assignment_ref import DeckEntranceAssignmentRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceAssignmentRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of DECK ENTRANCE ASSIGNMENTs.
    """

    class Meta:
        name = "deckEntranceAssignmentRefs_RelStructure"

    deck_entrance_assignment_ref: Sequence[DeckEntranceAssignmentRef] = field(
        default_factory=list,
        metadata={
            "name": "deckEntranceAssignmentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
