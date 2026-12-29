from __future__ import annotations

from dataclasses import dataclass, field

from .place_in_sequence_versioned_child_structure import (
    PlaceInSequenceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceInSequence(PlaceInSequenceVersionedChildStructure):
    """
    Point traversed by a NAVIGATION PATH in sequence.

    May be a PLACE PATH JUNCTION or POINT.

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
