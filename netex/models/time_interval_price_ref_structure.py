from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_time_interval_price_ref_structure_type import (
    NameOfClassTimeIntervalPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeIntervalPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a TIME INTERVAL PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TimeIntervalPriceRefStructure
    """

    name_of_ref_class: NameOfClassTimeIntervalPriceRefStructureType = field(
        default=NameOfClassTimeIntervalPriceRefStructureType.TIME_INTERVAL_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
