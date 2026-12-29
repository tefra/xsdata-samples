from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sensor_in_entrance_ref_structure_type import (
    NameOfClassSensorInEntranceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorInEntranceRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a SENSOR IN ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SensorInEntranceRefStructure
    """

    name_of_ref_class: NameOfClassSensorInEntranceRefStructureType = field(
        default=NameOfClassSensorInEntranceRefStructureType.SENSOR_IN_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
