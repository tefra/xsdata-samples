from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_entrance_sensor_ref_structure_type import (
    NameOfClassEntranceSensorRefStructureType,
)
from .sensor_equipment_ref_structure import SensorEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceSensorRefStructure(SensorEquipmentRefStructure):
    """
    Type for a reference to an ENTRANCE SENSOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            EntranceSensorRefStructure
    """

    name_of_ref_class: NameOfClassEntranceSensorRefStructureType = field(
        default=NameOfClassEntranceSensorRefStructureType.ENTRANCE_SENSOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
