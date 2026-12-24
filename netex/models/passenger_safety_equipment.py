from __future__ import annotations

from dataclasses import dataclass, field

from .passenger_safety_equipment_version_structure import (
    PassengerSafetyEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerSafetyEquipment(PassengerSafetyEquipmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
