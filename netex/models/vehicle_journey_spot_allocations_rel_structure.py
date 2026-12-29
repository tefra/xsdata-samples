from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .vehicle_journey_spot_allocation import VehicleJourneySpotAllocation

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneySpotAllocationsRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of VEHICLE JOURNEY SPOT ALLOCATIONs.
    """

    class Meta:
        name = "vehicleJourneySpotAllocations_RelStructure"

    vehicle_journey_spot_allocation: Sequence[VehicleJourneySpotAllocation] = (
        field(
            default_factory=list,
            metadata={
                "name": "VehicleJourneySpotAllocation",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
                "min_occurs": 1,
            },
        )
    )
