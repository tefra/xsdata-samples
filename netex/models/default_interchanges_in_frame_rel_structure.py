from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .default_interchange import DefaultInterchange

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DefaultInterchangesInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of DEFAULT INTERCHANGEs.
    """

    class Meta:
        name = "defaultInterchangesInFrame_RelStructure"

    default_interchange: Sequence[DefaultInterchange] = field(
        default_factory=list,
        metadata={
            "name": "DefaultInterchange",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
