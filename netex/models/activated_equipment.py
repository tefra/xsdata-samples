from __future__ import annotations

from dataclasses import dataclass, field

from .activated_equipment_version_structure import (
    ActivatedEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivatedEquipment(ActivatedEquipmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
