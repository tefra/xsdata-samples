from __future__ import annotations

from dataclasses import dataclass

from .help_point_equipment_ref_structure import HelpPointEquipmentRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HelpPointEquipmentRef(HelpPointEquipmentRefStructure):
    """
    Reference of an HELP POINT EQUIPMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
