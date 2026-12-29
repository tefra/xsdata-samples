from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .path_link_in_sequence import PathLinkInSequence
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PathLinksInSequenceRelStructure(StrictContainmentAggregationStructure):
    """
    A collection of one or more PATH LINKs in SEQUENCE.
    """

    class Meta:
        name = "pathLinksInSequence_RelStructure"

    path_link_in_sequence: Sequence[PathLinkInSequence] = field(
        default_factory=list,
        metadata={
            "name": "PathLinkInSequence",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
