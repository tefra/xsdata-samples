from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassEntranceSensorRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    EntranceSensor.
    """

    ENTRANCE_SENSOR = "EntranceSensor"
