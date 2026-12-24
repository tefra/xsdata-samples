from __future__ import annotations

from dataclasses import dataclass, field

from .deck_space_capacity_versioned_child_structure import (
    DeckSpaceCapacityVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckSpaceCapacity(DeckSpaceCapacityVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
