from __future__ import annotations

from dataclasses import dataclass

from .vehicle_journey_spot_allocation_ref_structure import (
    VehicleJourneySpotAllocationRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneySpotAllocationRef(
    VehicleJourneySpotAllocationRefStructure
):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
