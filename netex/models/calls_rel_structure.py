from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .call import Call
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CallsRelStructure(StrictContainmentAggregationStructure):
    """
    CALLs associated with entity.
    """

    class Meta:
        name = "calls_RelStructure"

    call: Sequence[Call] = field(
        default_factory=list,
        metadata={
            "name": "Call",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 2,
        },
    )
