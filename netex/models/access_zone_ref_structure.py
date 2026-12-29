from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_access_zone_ref_structure_type import (
    NameOfClassAccessZoneRefStructureType,
)
from .zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AccessZoneRefStructure(ZoneRefStructure):
    """
    Type for reference to an ACCESS ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            AccessZoneRefStructure
    """

    name_of_ref_class: NameOfClassAccessZoneRefStructureType = field(
        default=NameOfClassAccessZoneRefStructureType.ACCESS_ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
