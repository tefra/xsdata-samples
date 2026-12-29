from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_tariff_ref_structure_type import (
    NameOfClassTypeOfTariffRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfTariffRefStructure(TypeOfValueRefStructure):
    """
    Type for a TYPE OF TARIFF.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfTariffRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfTariffRefStructureType = field(
        default=NameOfClassTypeOfTariffRefStructureType.TYPE_OF_TARIFF,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
