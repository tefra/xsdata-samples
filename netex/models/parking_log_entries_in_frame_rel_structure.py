from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .parking_bay_condition import ParkingBayCondition
from .rental_availability import RentalAvailability

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingLogEntriesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of PARKING LOG ENTRYs in a frame.
    """

    class Meta:
        name = "parkingLogEntriesInFrame_RelStructure"

    parking_log_entry_dummy: Sequence[
        ParkingBayCondition | RentalAvailability
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ParkingBayCondition",
                    "type": ParkingBayCondition,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RentalAvailability",
                    "type": RentalAvailability,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
