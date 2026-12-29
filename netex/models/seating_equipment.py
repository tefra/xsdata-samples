from __future__ import annotations

from dataclasses import dataclass, field

from .seating_equipment_version_structure import (
    SeatingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SeatingEquipment(SeatingEquipmentVersionStructure):
    """
    Specialisation of WAITING EQUIPMENT describing the properties of
    seating.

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
