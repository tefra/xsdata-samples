from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_version_structure import AccessEquipmentVersionStructure
from .lighting_enumeration import LightingEnumeration
from .lighting_on_method_enumeration import LightingOnMethodEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceLightingVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for a PLACE LIGHTING EQUIPMENT.

    Attributes:
        lighting: Nature of Lighting.
        always_lit: Whether Place is always lit.
        lighting_on_method: Method by which lighting is switched on.
            v1.1
    """

    class Meta:
        name = "PlaceLighting_VersionStructure"

    lighting: LightingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Lighting",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    always_lit: bool | None = field(
        default=None,
        metadata={
            "name": "AlwaysLit",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lighting_on_method: LightingOnMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "LightingOnMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
