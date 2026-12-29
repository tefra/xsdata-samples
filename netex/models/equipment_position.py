from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_position_structure import EquipmentPositionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentPosition(EquipmentPositionStructure):
    """
    The precise position within an EQUIPMENT PLACE where particular
    EQUIPMENT is placed.

    Attributes:
        id: Identifier of EQUIPMENT POSITION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
