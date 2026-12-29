from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_safety_equipment_ref_structure_type import (
    NameOfClassPassengerSafetyEquipmentRefStructureType,
)
from .passenger_equipment_ref_structure import PassengerEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSafetyEquipmentRefStructure(PassengerEquipmentRefStructure):
    """
    Type for a reference to an PASSENGER SAFETY EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerSafetyEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassPassengerSafetyEquipmentRefStructureType = field(
        default=NameOfClassPassengerSafetyEquipmentRefStructureType.PASSENGER_SAFETY_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
