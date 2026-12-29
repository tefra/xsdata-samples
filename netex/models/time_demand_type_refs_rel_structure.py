from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .time_demand_type_ref import TimeDemandTypeRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandTypeRefsRelStructure(OneToManyRelationshipStructure):
    """
    Data type for a collection of one or more references to a TIME DEMAND
    TYPE.
    """

    class Meta:
        name = "timeDemandTypeRefs_RelStructure"

    time_demand_type_ref: Sequence[TimeDemandTypeRef] = field(
        default_factory=list,
        metadata={
            "name": "TimeDemandTypeRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
