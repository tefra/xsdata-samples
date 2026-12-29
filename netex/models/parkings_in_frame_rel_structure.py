from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .parking import Parking
from .recharging_station import RechargingStation

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of PARKING.
    """

    class Meta:
        name = "parkingsInFrame_RelStructure"

    parking_dummy: Sequence[RechargingStation | Parking] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "RechargingStation",
                    "type": RechargingStation,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "Parking",
                    "type": Parking,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
