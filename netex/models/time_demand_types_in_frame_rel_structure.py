from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .time_demand_type import TimeDemandType

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeDemandTypesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of TIME DEMAND TYPE.
    """

    class Meta:
        name = "timeDemandTypesInFrame_RelStructure"

    time_demand_type: Sequence[TimeDemandType] = field(
        default_factory=list,
        metadata={
            "name": "TimeDemandType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
