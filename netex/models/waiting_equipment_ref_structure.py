from __future__ import annotations

from dataclasses import dataclass

from .site_equipment_ref_structure import SiteEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class WaitingEquipmentRefStructure(SiteEquipmentRefStructure):
    """
    Type for a reference to an WAITING EQUIPMENT.
    """
