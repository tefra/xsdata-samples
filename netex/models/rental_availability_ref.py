from __future__ import annotations

from dataclasses import dataclass

from .parking_bay_status_ref_structure import ParkingBayStatusRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalAvailabilityRef(ParkingBayStatusRefStructure):
    """
    Reference to a RENTAL AVAILABILITY. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
