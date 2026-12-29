from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_ref_structure import InstalledEquipmentRefStructure
from .name_of_class_passenger_information_equipment_ref_structure_type import (
    NameOfClassPassengerInformationEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerInformationEquipmentRefStructure(
    InstalledEquipmentRefStructure
):
    """
    Type for a reference to a PASSENGER INFORMATION EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerInformationEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassPassengerInformationEquipmentRefStructureType = field(
        default=NameOfClassPassengerInformationEquipmentRefStructureType.PASSENGER_INFORMATION_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
