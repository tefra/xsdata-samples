from __future__ import annotations

from dataclasses import dataclass

from .sensor_equipment_version_structure import SensorEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotSensorVersionStructure(SensorEquipmentVersionStructure):
    """
    Type for a SPOT SENSOR.
    """

    class Meta:
        name = "SpotSensor_VersionStructure"
