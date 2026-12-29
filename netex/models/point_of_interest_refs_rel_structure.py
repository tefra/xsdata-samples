from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .point_of_interest_ref import PointOfInterestRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a collection of one or more POINTs OF INTEREST.
    """

    class Meta:
        name = "pointOfInterestRefs_RelStructure"

    point_of_interest_ref: Sequence[PointOfInterestRef] = field(
        default_factory=list,
        metadata={
            "name": "PointOfInterestRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
