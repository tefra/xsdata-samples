from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .data_object_delivery import DataObjectDelivery

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeliveriesStructure:
    """
    Type for Deliveries for Service.

    Attributes:
        data_object_delivery: Delivery for Stop Event service.
    """

    data_object_delivery: Sequence[DataObjectDelivery] = field(
        default_factory=list,
        metadata={
            "name": "DataObjectDelivery",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
