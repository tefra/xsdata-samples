from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .surface_type_enumeration import SurfaceTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RoughSurfaceStructure(AccessEquipmentVersionStructure):
    """
    Type for a ROUGH SURFACE.

    Attributes:
        surface_type: Type of Surface.
        visual_contrast: Whether there is visual contrast compared to
            the immediate surroundings.
        suitable_for_cycles: Whether equipment is suitable for cycles.
    """

    surface_type: SurfaceTypeEnumeration = field(
        metadata={
            "name": "SurfaceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    visual_contrast: bool | None = field(
        default=None,
        metadata={
            "name": "VisualContrast",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    suitable_for_cycles: bool | None = field(
        default=None,
        metadata={
            "name": "SuitableForCycles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
