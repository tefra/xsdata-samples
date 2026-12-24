from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_spot_allocation_versioned_child_structure import (
    PassengerSpotAllocationVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocation(PassengerSpotAllocationVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
