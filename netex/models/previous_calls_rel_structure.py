from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .previous_call import PreviousCall
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PreviousCallsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for List of PREVIOUS CALLs.
    """

    class Meta:
        name = "previousCalls_RelStructure"

    previous_call: Sequence[PreviousCall] = field(
        default_factory=list,
        metadata={
            "name": "PreviousCall",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
