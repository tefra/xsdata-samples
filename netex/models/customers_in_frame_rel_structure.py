from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .customer import Customer
from .frame_containment_structure import FrameContainmentStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CustomersInFrameRelStructure(FrameContainmentStructure):
    """
    Type for containment in frame of CUSTOMERs.
    """

    class Meta:
        name = "customersInFrame_RelStructure"

    customer: Sequence[Customer] = field(
        default_factory=list,
        metadata={
            "name": "Customer",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
