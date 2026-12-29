from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .responsibility_set import ResponsibilitySet

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilitySetsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment in frame of RESPONSIBILITY SETs.
    """

    class Meta:
        name = "responsibilitySetsInFrame_RelStructure"

    responsibility_set: Sequence[ResponsibilitySet] = field(
        default_factory=list,
        metadata={
            "name": "ResponsibilitySet",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
