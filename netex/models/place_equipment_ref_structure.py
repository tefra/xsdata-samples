from __future__ import annotations

from dataclasses import dataclass

from .installed_equipment_ref_structure import InstalledEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PlaceEquipmentRefStructure(InstalledEquipmentRefStructure):
    """
    Type for a reference to an PLACE EQUIPMENT.
    """
