from __future__ import annotations

from dataclasses import dataclass, field

from .trolley_stand_equipment_version_structure import (
    TrolleyStandEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrolleyStandEquipment(TrolleyStandEquipmentVersionStructure):
    """
    Specialisation of SITE EQUIPMENT for TROLLEY STANDs.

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
