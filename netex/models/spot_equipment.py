from __future__ import annotations

from dataclasses import dataclass, field

from .spot_equipment_version_structure import SpotEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotEquipment(SpotEquipmentVersionStructure):
    """
    An abstract EQUIPMENT in a LOCATABLE SPOT providing a onboard seat, bed
    or other amenity. +V2.0.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
