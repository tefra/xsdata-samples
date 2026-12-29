from __future__ import annotations

from dataclasses import dataclass, field

from .refuelling_equipment_version_structure import (
    RefuellingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RefuellingEquipment(RefuellingEquipmentVersionStructure):
    """
    Specialisation of PLACE EQUIPMENT for REFUELLING. +v1.2.2.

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
