from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_equipment_version_structure import (
    EntranceEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntranceEquipment(EntranceEquipmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
