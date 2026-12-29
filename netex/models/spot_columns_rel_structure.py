from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .spot_column import SpotColumn

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotColumnsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of SPOT COLUMNs.
    """

    class Meta:
        name = "spotColumns_RelStructure"

    spot_column: Sequence[SpotColumn] = field(
        default_factory=list,
        metadata={
            "name": "SpotColumn",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
