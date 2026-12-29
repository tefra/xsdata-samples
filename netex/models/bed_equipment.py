from __future__ import annotations

from dataclasses import dataclass, field

from .bed_equipment_version_structure import BedEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BedEquipment(BedEquipmentVersionStructure):
    """
    A specialisation of SPOT EQUIPMENT describing the detailed properties
    of a bed. +v2.0.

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
