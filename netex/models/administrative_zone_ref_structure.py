from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_administrative_zone_ref_structure_type import (
    NameOfClassAdministrativeZoneRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AdministrativeZoneRefStructure(ZoneRefStructure):
    name_of_ref_class: NameOfClassAdministrativeZoneRefStructureType = field(
        default=NameOfClassAdministrativeZoneRefStructureType.ADMINISTRATIVE_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
