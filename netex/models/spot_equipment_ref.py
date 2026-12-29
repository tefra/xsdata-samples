from __future__ import annotations

from dataclasses import dataclass

from .spot_equipment_ref_structure import SpotEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotEquipmentRef(SpotEquipmentRefStructure):
    """
    Identifier of a SPOT EQUIPMENT. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
