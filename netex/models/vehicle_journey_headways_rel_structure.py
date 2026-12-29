from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)
from .vehicle_journey_headway import VehicleJourneyHeadway

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyHeadwaysRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of a VEHICLE JOURNEY FREQUENCies.

    Attributes:
        vehicle_journey_headway: VEHICLE JOURNEY FREQUENCY for a
            specified TIME DEMAND TYPE.
    """

    class Meta:
        name = "vehicleJourneyHeadways_RelStructure"

    vehicle_journey_headway: Sequence[VehicleJourneyHeadway] = field(
        default_factory=list,
        metadata={
            "name": "VehicleJourneyHeadway",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
