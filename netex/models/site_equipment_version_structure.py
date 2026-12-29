from __future__ import annotations

from dataclasses import dataclass

from .place_equipment_version_structure import PlaceEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SiteEquipmentVersionStructure(PlaceEquipmentVersionStructure):
    """
    Type for a SITE EQUIPMENT.
    """

    class Meta:
        name = "SiteEquipment_VersionStructure"
