from __future__ import annotations

from dataclasses import dataclass, field

from .installed_equipment_version_structure import (
    InstalledEquipmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotEquipmentDummy(InstalledEquipmentVersionStructure):
    """
    An abstract EQUIPMENT in a LOCATABLE SPOT providing a onboard seat, bed
    or other amenity. +V2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        name = "SpotEquipment_Dummy"
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
