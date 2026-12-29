from __future__ import annotations

from dataclasses import dataclass

from .passenger_spot_allocation_ref_structure import (
    PassengerSpotAllocationRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSpotAllocationRef(PassengerSpotAllocationRefStructure):
    """
    Reference to a PASSENGER SPOT ALLOCATION. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
