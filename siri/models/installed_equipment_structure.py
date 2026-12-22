from __future__ import annotations

from dataclasses import dataclass

from siri.models.abstract_equipment_structure import AbstractEquipmentStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class InstalledEquipmentStructure(AbstractEquipmentStructure):
    """
    Type for INSTALLED EQUIPMENT.
    """
