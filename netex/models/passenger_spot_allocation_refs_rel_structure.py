from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .passenger_spot_allocation_ref import PassengerSpotAllocationRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocationRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of PASSENGER SPOT ALLOCATIONs.
    """

    class Meta:
        name = "passengerSpotAllocationRefs_RelStructure"

    passenger_spot_allocation_ref: Sequence[PassengerSpotAllocationRef] = (
        field(
            default_factory=list,
            metadata={
                "name": "PassengerSpotAllocationRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )
    )
