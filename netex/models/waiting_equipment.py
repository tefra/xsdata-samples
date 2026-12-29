from __future__ import annotations

from dataclasses import dataclass, field

from .waiting_equipment_version_structure import (
    WaitingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WaitingEquipment(WaitingEquipmentVersionStructure):
    """
    Specialisation of SITE EQUIPMENT for WAITING EQUIPMENTs (shelter,
    waiting room, etc.).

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
