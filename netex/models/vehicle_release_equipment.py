from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_release_equipment_version_structure import (
    VehicleReleaseEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleReleaseEquipment(VehicleReleaseEquipmentVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
