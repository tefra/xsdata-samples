from __future__ import annotations

from dataclasses import dataclass, field

from .controllable_element_in_sequence_versioned_child_structure import (
    ControllableElementInSequenceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControllableElementInSequence(
    ControllableElementInSequenceVersionedChildStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
