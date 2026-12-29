from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_type_of_passenger_information_equipment_ref_structure_type import (
    NameOfClassTypeOfPassengerInformationEquipmentRefStructureType,
)
from .type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfPassengerInformationEquipmentRefStructure(TypeOfValueRefStructure):
    """
    Type for a reference to a TYPE OF PASSENGER INFORMATION EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TypeOfPassengerInformationEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassTypeOfPassengerInformationEquipmentRefStructureType = field(
        default=NameOfClassTypeOfPassengerInformationEquipmentRefStructureType.TYPE_OF_PASSENGER_INFORMATION_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
