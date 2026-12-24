from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_geographical_interval_price_ref_structure_type import (
    NameOfClassGeographicalIntervalPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalIntervalPriceRefStructure(FarePriceRefStructure):
    name_of_ref_class: NameOfClassGeographicalIntervalPriceRefStructureType = field(
        default=NameOfClassGeographicalIntervalPriceRefStructureType.GEOGRAPHICAL_INTERVAL_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
