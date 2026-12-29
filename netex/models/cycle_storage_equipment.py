from __future__ import annotations

from dataclasses import dataclass, field

from .cycle_storage_equipment_version_structure import (
    CycleStorageEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CycleStorageEquipment(CycleStorageEquipmentVersionStructure):
    """
    Specialisation of PLACE EQUIPMENT for cycle storage.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
