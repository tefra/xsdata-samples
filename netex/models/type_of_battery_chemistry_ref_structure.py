from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_battery_chemistry_ref_structure_type import (
    NameOfClassTypeOfBatteryChemistryRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfBatteryChemistryRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF BATTERY CHEMISTRY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfBatteryChemistryRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfBatteryChemistryRefStructureType = field(
        default=NameOfClassTypeOfBatteryChemistryRefStructureType.TYPE_OF_BATTERY_CHEMISTRY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
