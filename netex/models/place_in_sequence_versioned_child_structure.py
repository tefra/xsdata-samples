from __future__ import annotations

from dataclasses import dataclass, field

from .path_links_in_sequence_rel_structure import (
    PathLinksInSequenceRelStructure,
)
from .place_ref_structure import PlaceRefStructure
from .point_in_link_sequence_versioned_child_structure import (
    PointInLinkSequenceVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceInSequenceVersionedChildStructure(
    PointInLinkSequenceVersionedChildStructure
):
    """
    Type for a PLACE in SEQUENCE.

    Attributes:
        place_ref: Reference to a Place or Site Component , that is
            QUAY, ACCESS SPACE or BOARDING POSITION or PATH JUNCTION.
        branch_level: Branching level of place.
        onward_links: Onward links from this point.
    """

    class Meta:
        name = "PlaceInSequence_VersionedChildStructure"

    place_ref: PlaceRefStructure | None = field(
        default=None,
        metadata={
            "name": "PlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    branch_level: str | None = field(
        default=None,
        metadata={
            "name": "BranchLevel",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    onward_links: PathLinksInSequenceRelStructure | None = field(
        default=None,
        metadata={
            "name": "onwardLinks",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
