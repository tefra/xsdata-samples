from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_beacon_equipment_ref_structure_type import (
    NameOfClassPassengerBeaconEquipmentRefStructureType,
)
from .passenger_equipment_ref_structure import PassengerEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBeaconEquipmentRefStructure(PassengerEquipmentRefStructure):
    name_of_ref_class: NameOfClassPassengerBeaconEquipmentRefStructureType = field(
        default=NameOfClassPassengerBeaconEquipmentRefStructureType.PASSENGER_BEACON_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
