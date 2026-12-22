from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_2 import Extensions2
from siri.models.installed_equipment_structure import (
    InstalledEquipmentStructure,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class PlaceEquipmentStructure(InstalledEquipmentStructure):
    """
    Type for SITE EQUIPMENT.
    """

    extensions: Extensions2 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )
