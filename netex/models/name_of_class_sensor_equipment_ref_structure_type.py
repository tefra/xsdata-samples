from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSensorEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SensorEquipment.
    """

    ENTRANCE_SENSOR = "EntranceSensor"
    SENSOR_EQUIPMENT = "SensorEquipment"
    SPOT_SENSOR = "SpotSensor"
