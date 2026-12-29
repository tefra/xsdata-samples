from __future__ import annotations

from dataclasses import dataclass, field

from .vehicle_charging_equipment_version_structure import (
    VehicleChargingEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleChargingEquipment(VehicleChargingEquipmentVersionStructure):
    """
    Specialisation of PLACE EQUIPMENT for vehicle charging.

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
