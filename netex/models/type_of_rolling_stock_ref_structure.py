from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_rolling_stock_ref_structure_type import (
    NameOfClassTypeOfRollingStockRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfRollingStockRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF ROLLING STOCK.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfRollingStockRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfRollingStockRefStructureType = field(
        default=NameOfClassTypeOfRollingStockRefStructureType.TYPE_OF_ROLLING_STOCK,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
