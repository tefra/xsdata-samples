from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_versioned_child_structure import (
    FarePriceVersionedChildStructure,
)
from .time_unit_ref import TimeUnitRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeUnitPriceVersionedChildStructure(FarePriceVersionedChildStructure):
    """
    Type for a TIME UNIT PRICEs.
    """

    class Meta:
        name = "TimeUnitPrice_VersionedChildStructure"

    time_unit_ref: TimeUnitRef | None = field(
        default=None,
        metadata={
            "name": "TimeUnitRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
