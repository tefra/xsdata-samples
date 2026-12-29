from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .timeband import Timeband

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimebandsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of TIME BANDs.
    """

    class Meta:
        name = "timebandsInFrame_RelStructure"

    timeband: Sequence[Timeband] = field(
        default_factory=list,
        metadata={
            "name": "Timeband",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
