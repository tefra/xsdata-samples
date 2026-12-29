from __future__ import annotations

from dataclasses import dataclass, field

from .deck_space_capacity_versioned_child_structure import (
    DeckSpaceCapacityVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckSpaceCapacity(DeckSpaceCapacityVersionedChildStructure):
    """
    The capacity of a DECK SPACE for passengers and other payload in terms
    of TYPES OF LOCATABLE SPOTs. +v2.0.

    Attributes:
        id: Identifier of DECK SPACE CAPACITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
