from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_ref_structure import EquipmentRefStructure
from .name_of_class_battery_equipment_ref_structure_type import (
    NameOfClassBatteryEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BatteryEquipmentRefStructure(EquipmentRefStructure):
    """
    Type for a reference to an BATTERY EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            BatteryEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassBatteryEquipmentRefStructureType = field(
        default=NameOfClassBatteryEquipmentRefStructureType.BATTERY_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
