from __future__ import annotations

from dataclasses import dataclass

from .equipment_ref_structure import EquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceRefStructure(EquipmentRefStructure):
    """
    Type for a reference to a MOBILITY SERVICE.
    """
