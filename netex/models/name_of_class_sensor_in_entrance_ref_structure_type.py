from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSensorInEntranceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SensorInEntrance.
    """

    SENSOR_IN_ENTRANCE = "SensorInEntrance"
