from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .recharging_bay import RechargingBay

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingBaysRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of RECHARGING BAYs.

    Attributes:
        recharging_bay: Can be a STOP PLACE, VEHICLE MEETING POINT, TAXI
            RANK.
    """

    class Meta:
        name = "rechargingBays_RelStructure"

    recharging_bay: Sequence[RechargingBay] = field(
        default_factory=list,
        metadata={
            "name": "RechargingBay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
