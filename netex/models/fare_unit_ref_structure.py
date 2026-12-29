from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_fare_unit_ref_structure_type import (
    NameOfClassFareUnitRefStructureType,
)
from .priceable_object_ref_structure import PriceableObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareUnitRefStructure(PriceableObjectRefStructure):
    """
    Type for Reference to a FARE UNIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FareUnitRefStructure
    """

    name_of_ref_class: NameOfClassFareUnitRefStructureType = field(
        default=NameOfClassFareUnitRefStructureType.FARE_UNIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
