from __future__ import annotations

from dataclasses import dataclass, field

from .recharging_equipment_profile_version_structure import (
    RechargingEquipmentProfileVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingEquipmentProfile(RechargingEquipmentProfileVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
