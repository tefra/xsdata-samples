from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_sensor_in_spot_ref_structure_type import (
    NameOfClassSensorInSpotRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorInSpotRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a SENSOR IN SPOT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            SensorInSpotRefStructure
    """

    name_of_ref_class: NameOfClassSensorInSpotRefStructureType = field(
        default=NameOfClassSensorInSpotRefStructureType.SENSOR_IN_SPOT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
