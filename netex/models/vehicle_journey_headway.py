from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_journey_headway_versioned_child_structure import (
    VehicleJourneyHeadwayVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyHeadway(VehicleJourneyHeadwayVersionedChildStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
