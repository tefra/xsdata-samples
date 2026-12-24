from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_site_equipment_ref_structure_type import (
    NameOfClassSiteEquipmentRefStructureType,
)
from .site_equipment_ref_structure import SiteEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LuggageLockerEquipmentRefStructure(SiteEquipmentRefStructure):
    name_of_ref_class: NameOfClassSiteEquipmentRefStructureType = field(
        default=NameOfClassSiteEquipmentRefStructureType.LUGGAGE_LOCKER_EQUIPMENT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
