from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_zone_projection_ref_structure_type import (
    NameOfClassZoneProjectionRefStructureType,
)
from .projection_ref_structure import ProjectionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneProjectionRefStructure(ProjectionRefStructure):
    """
    Type for a reference to a ZONE PROJECTION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ZoneProjectionRefStructure
    """

    name_of_ref_class: NameOfClassZoneProjectionRefStructureType = field(
        default=NameOfClassZoneProjectionRefStructureType.ZONE_PROJECTION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
