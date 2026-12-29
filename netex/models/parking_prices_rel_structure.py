from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .cell_ref import CellRef
from .parking_price_ref import ParkingPriceRef
from .priceable_object_version_structure import (
    ParkingPriceVersionedChildStructure,
)
from .strict_containment_aggregation_structure import (
    StrictContainmentAggregationStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingPricesRelStructure(StrictContainmentAggregationStructure):
    """
    Type for a list of PARKING TARIFF PRICEs.
    """

    class Meta:
        name = "parkingPrices_RelStructure"

    parking_price_ref_or_cell_ref_or_parking_price: Sequence[
        ParkingPriceRef | CellRef | ParkingPriceVersionedChildStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ParkingPriceRef",
                    "type": ParkingPriceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CellRef",
                    "type": CellRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ParkingPrice",
                    "type": ParkingPriceVersionedChildStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
