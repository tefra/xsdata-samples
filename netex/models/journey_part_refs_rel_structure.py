from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .journey_part_ref import JourneyPartRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class JourneyPartRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of JOURNEY PARTs.
    """

    class Meta:
        name = "journeyPartRefs_RelStructure"

    journey_part_ref: Sequence[JourneyPartRef] = field(
        default_factory=list,
        metadata={
            "name": "JourneyPartRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
