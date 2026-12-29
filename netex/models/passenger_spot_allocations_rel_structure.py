from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .passenger_spot_allocation import PassengerSpotAllocation

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocationsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of PASSENGER SPOT ALLOCATIONs.
    """

    class Meta:
        name = "passengerSpotAllocations_RelStructure"

    passenger_spot_allocation: Sequence[PassengerSpotAllocation] = field(
        default_factory=list,
        metadata={
            "name": "PassengerSpotAllocation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
