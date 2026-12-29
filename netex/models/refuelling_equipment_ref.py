from __future__ import annotations

from dataclasses import dataclass

from .refuelling_equipment_ref_structure import RefuellingEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RefuellingEquipmentRef(RefuellingEquipmentRefStructure):
    """
    Identifier of an REFUELLING EQUIPMENT. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
