from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .contract import Contract

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ContractsInFrameRelStructure(ContainmentAggregationStructure):
    """
    Type for containment of CONTRACTs in frame.
    """

    class Meta:
        name = "contractsInFrame_RelStructure"

    contract: Sequence[Contract] = field(
        default_factory=list,
        metadata={
            "name": "Contract",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
