from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_ref_structure import InstalledEquipmentRefStructure
from .name_of_class_vehicle_release_equipment_ref_structure_type import (
    NameOfClassVehicleReleaseEquipmentRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleReleaseEquipmentRefStructure(InstalledEquipmentRefStructure):
    """
    Type for a reference to an VEHICLE RELEASE EQUIPMENT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleReleaseEquipmentRefStructure
    """

    name_of_ref_class: NameOfClassVehicleReleaseEquipmentRefStructureType = field(
        default=NameOfClassVehicleReleaseEquipmentRefStructureType.VEHICLE_RELEASE_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
