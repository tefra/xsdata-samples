from __future__ import annotations

from dataclasses import dataclass

from .sensor_equipment_version_structure import SensorEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceSensorVersionStructure(SensorEquipmentVersionStructure):
    """
    Type for a ENTRANCE SENSOR.
    """

    class Meta:
        name = "EntranceSensor_VersionStructure"
