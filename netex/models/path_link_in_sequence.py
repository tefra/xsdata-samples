from __future__ import annotations

from dataclasses import dataclass, field

from .path_link_in_sequence_versioned_child_structure import (
    PathLinkInSequenceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinkInSequence(PathLinkInSequenceVersionedChildStructure):
    """
    A step of a NAVIGATION PATH indicating traversal of a particular PATH
    LINK as part of a recommended route.

    The same PATH LINK may occur in different sequences in different
    NAVIGATION PATHs.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
