from __future__ import annotations

from dataclasses import dataclass, field

from .battery_equipment_version_structure import (
    BatteryEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class BatteryEquipment(BatteryEquipmentVersionStructure):
    """
    Specialisation of INSTALLED EQUIPMENT for BATTERY. +v1.2.2.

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
