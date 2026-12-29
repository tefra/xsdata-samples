from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCycleStorageEquipmentRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    CycleStorageEquipment.
    """

    CYCLE_STORAGE_EQUIPMENT = "CycleStorageEquipment"
