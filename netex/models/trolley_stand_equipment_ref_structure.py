from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_trolley_stand_equipment_ref_structure_type import (
    NameOfClassTrolleyStandEquipmentRefStructureType,
)
from .site_equipment_ref_structure import SiteEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrolleyStandEquipmentRefStructure(SiteEquipmentRefStructure):
    """
    Type for a reference to an TROLLEY STAND EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TrolleyStandEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassTrolleyStandEquipmentRefStructureType = field(
        default=NameOfClassTrolleyStandEquipmentRefStructureType.TROLLEY_STAND_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
