from __future__ import annotations

from dataclasses import dataclass, field

from .fare_price_ref_structure import FarePriceRefStructure
from .name_of_class_series_constraint_price_ref_structure_type import (
    NameOfClassSeriesConstraintPriceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeriesConstraintPriceRefStructure(FarePriceRefStructure):
    """
    Type for Reference to a SERIES CONSTRAINT PRICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SeriesConstraintPriceRefStructure
    """

    name_of_ref_class: NameOfClassSeriesConstraintPriceRefStructureType = field(
        default=NameOfClassSeriesConstraintPriceRefStructureType.SERIES_CONSTRAINT_PRICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
