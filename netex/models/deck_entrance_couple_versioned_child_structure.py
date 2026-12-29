from __future__ import annotations

from dataclasses import dataclass, field

from .deck_entrance_ref_structure import DeckEntranceRefStructure
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckEntranceCoupleVersionedChildStructure(VersionedChildStructure):
    """
    Type for a DECK ENTRANCE COUPLE.

    Attributes:
        name: Name of DECK ENTRANCE COUPLE.
        from_deck_entrance_ref: DECK ENTRANCE from which couple links..
        to_deck_entrance_ref: DECK ENTRANCE to which couple links..
    """

    class Meta:
        name = "DeckEntranceCouple_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_deck_entrance_ref: DeckEntranceRefStructure = field(
        metadata={
            "name": "FromDeckEntranceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_deck_entrance_ref: DeckEntranceRefStructure = field(
        metadata={
            "name": "ToDeckEntranceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
