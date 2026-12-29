from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_ref_structure import InstalledEquipmentRefStructure
from .name_of_class_sensor_equipment_ref_structure_type import (
    NameOfClassSensorEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorEquipmentRefStructure(InstalledEquipmentRefStructure):
    """
    Type for a reference to a SENSOR EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SensorEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassSensorEquipmentRefStructureType = field(
        default=NameOfClassSensorEquipmentRefStructureType.SENSOR_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
