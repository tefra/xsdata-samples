from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)
from .suitability import Suitability

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SuitabilitiesRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of SUITABILITies.
    """

    class Meta:
        name = "suitabilities_RelStructure"

    suitability: Sequence[Suitability] = field(
        default_factory=list,
        metadata={
            "name": "Suitability",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
