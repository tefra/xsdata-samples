from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .onward_call import OnwardCall
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnwardCallsRelStructure(StrictContainmentAggregationStructure):
    """
    Type for List of ONWARD CALLs.

    Attributes:
        onward_call: Onward class after the current call.
    """

    class Meta:
        name = "onwardCalls_RelStructure"

    onward_call: Sequence[OnwardCall] = field(
        default_factory=list,
        metadata={
            "name": "OnwardCall",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
