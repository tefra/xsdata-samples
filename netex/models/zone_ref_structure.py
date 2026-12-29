from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_points_ref_structure import GroupOfPointsRefStructure
from .name_of_class_zone_ref_structure_type import (
    NameOfClassZoneRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneRefStructure(GroupOfPointsRefStructure):
    """
    Type for a reference to a ZONE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ZoneRefStructure
    """

    name_of_ref_class: NameOfClassZoneRefStructureType = field(
        default=NameOfClassZoneRefStructureType.ZONE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
