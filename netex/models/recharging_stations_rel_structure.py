from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .recharging_station import RechargingStation

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStationsRelStructure(ContainmentAggregationStructure):
    class Meta:
        name = "rechargingStations_RelStructure"

    recharging_station: Sequence[RechargingStation] = field(
        default_factory=list,
        metadata={
            "name": "RechargingStation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
