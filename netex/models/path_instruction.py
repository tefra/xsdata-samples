from __future__ import annotations

from dataclasses import dataclass, field

from .path_instruction_versioned_child_structure import (
    PathInstructionVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathInstruction(PathInstructionVersionedChildStructure):
    """
    An instruction to a passenger for an individual step when following a
    PATH LINK. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
