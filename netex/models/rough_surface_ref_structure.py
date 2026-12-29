from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_ref_structure import AccessEquipmentRefStructure
from .name_of_class_rough_surface_ref_structure_type import (
    NameOfClassRoughSurfaceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoughSurfaceRefStructure(AccessEquipmentRefStructure):
    """
    Type for a reference to an ROUGH SURFACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RoughSurfaceRefStructure
    """

    name_of_ref_class: NameOfClassRoughSurfaceRefStructureType = field(
        default=NameOfClassRoughSurfaceRefStructureType.ROUGH_SURFACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
