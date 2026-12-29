from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .fare_contract_entries_rel_structure import SalesTransaction
from .frame_containment_structure import FrameContainmentStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesTransactionsInFrameRelStructure(FrameContainmentStructure):
    """
    Type for containment in frame of SALES TRANSACTIONs.
    """

    class Meta:
        name = "salesTransactionsInFrame_RelStructure"

    sales_transaction: Sequence[SalesTransaction] = field(
        default_factory=list,
        metadata={
            "name": "SalesTransaction",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
