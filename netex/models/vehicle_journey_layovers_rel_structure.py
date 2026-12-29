from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)
from .vehicle_journey_layover import VehicleJourneyLayover

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyLayoversRelStructure(
    StrictContainmentAggregationStructure
):
    """
    Type for a list of for a VEHICLE JOURNEY LAYOVERs.

    Attributes:
        vehicle_journey_layover: VEHICLE JOURNEY LAYOVER for a specified
            TIME DEMAND TYPE.
    """

    class Meta:
        name = "vehicleJourneyLayovers_RelStructure"

    vehicle_journey_layover: Sequence[VehicleJourneyLayover] = field(
        default_factory=list,
        metadata={
            "name": "VehicleJourneyLayover",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
