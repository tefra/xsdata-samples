from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .spot_row import SpotRow

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotRowsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of SPOT ROWs.
    """

    class Meta:
        name = "spotRows_RelStructure"

    spot_row: Sequence[SpotRow] = field(
        default_factory=list,
        metadata={
            "name": "SpotRow",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
