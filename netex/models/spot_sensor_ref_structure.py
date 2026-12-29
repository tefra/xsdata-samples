from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_spot_sensor_ref_structure_type import (
    NameOfClassSpotSensorRefStructureType,
)
from .sensor_equipment_ref_structure import SensorEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotSensorRefStructure(SensorEquipmentRefStructure):
    """
    Type for a reference to a SPOT SENSOR.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SpotSensorRefStructure
    """

    name_of_ref_class: NameOfClassSpotSensorRefStructureType = field(
        default=NameOfClassSpotSensorRefStructureType.SPOT_SENSOR,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
