from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .spot_allocation_method_ref import SpotAllocationMethodRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotAllocationMethodRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of TYPEs OF SPOT ALLOCATION METHOD.
    """

    class Meta:
        name = "spotAllocationMethodRefs_RelStructure"

    spot_allocation_method_ref: Sequence[SpotAllocationMethodRef] = field(
        default_factory=list,
        metadata={
            "name": "SpotAllocationMethodRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
