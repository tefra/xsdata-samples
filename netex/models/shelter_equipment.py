from __future__ import annotations

from dataclasses import dataclass, field

from .shelter_equipment_version_structure import (
    ShelterEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ShelterEquipment(ShelterEquipmentVersionStructure):
    """
    Specialisation of WAITING EQUIPMENT for a SHELTER.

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
