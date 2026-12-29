from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .flexible_line_ref import FlexibleLineRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleLineRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to a FLEXIBLE LINE.
    """

    class Meta:
        name = "flexibleLineRefs_RelStructure"

    flexible_line_ref: Sequence[FlexibleLineRef] = field(
        default_factory=list,
        metadata={
            "name": "FlexibleLineRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
