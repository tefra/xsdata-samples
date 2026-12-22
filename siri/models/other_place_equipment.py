from __future__ import annotations

from dataclasses import dataclass

from siri.models.place_equipment_structure import PlaceEquipmentStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class OtherPlaceEquipment(PlaceEquipmentStructure):
    """
    EQUIPMENT. that may be in a fixed within a SITe.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
