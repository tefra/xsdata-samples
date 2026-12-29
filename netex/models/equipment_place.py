from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_place_version_structure import EquipmentPlaceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentPlace(EquipmentPlaceVersionStructure):
    """
    Designated Place within a SITE for a locating EQUIPMENT.

    Attributes:
        id: Identifier of EQUIPMENT PLACE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
