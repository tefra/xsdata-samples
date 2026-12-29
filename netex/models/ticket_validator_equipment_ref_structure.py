from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_ticket_validator_equipment_ref_structure_type import (
    NameOfClassTicketValidatorEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TicketValidatorEquipmentRefStructure(EquipmentRefStructure):
    """
    Type for a reference to a TICKET VALIDATOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TicketValidatorEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassTicketValidatorEquipmentRefStructureType = field(
        default=NameOfClassTicketValidatorEquipmentRefStructureType.TICKET_VALIDATOR_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
