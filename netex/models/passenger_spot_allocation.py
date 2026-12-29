from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_spot_allocation_versioned_child_structure import (
    PassengerSpotAllocationVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocation(PassengerSpotAllocationVersionedChildStructure):
    """
    Current ALLOCATION of a LOCATABLE SPOT such as a passenger seat or
    on-board vehicle space to a customer between two STOP POINTs. +v2.0.

    Attributes:
        id: Identifier of PASSENGER SPOT ALLOCATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
