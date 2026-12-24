from __future__ import annotations

from dataclasses import dataclass, field

from .path_link_in_sequence_versioned_child_structure import (
    PathLinkInSequenceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinkInSequence(PathLinkInSequenceVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
