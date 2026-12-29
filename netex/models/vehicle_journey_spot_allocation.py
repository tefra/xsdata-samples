from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_journey_spot_allocation_version_structure import (
    VehicleJourneySpotAllocationVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneySpotAllocation(
    VehicleJourneySpotAllocationVersionStructure
):
    """
    The set of current allocations of on-board LOCATABLE SPOTs (i.e.,
    seats, vehicle berths, etc.) for a given NORMAL DATED VEHICLE JOURNEY.
    +v2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
