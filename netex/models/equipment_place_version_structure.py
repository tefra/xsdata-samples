from __future__ import annotations

from dataclasses import dataclass, field

from .equipment_positions_rel_structure import EquipmentPositionsRelStructure
from .equipments_rel_structure import EquipmentsRelStructure
from .site_element_version_structure import SiteElementVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EquipmentPlaceVersionStructure(SiteElementVersionStructure):
    """
    Type for an EQUIPMENT PLACE.

    Attributes:
        equipment_positions: Positions of EQUIPMENT.
        place_equipments: Items of EQUIPMENT that may be located in an
            EQUIPMENT PLACE.
    """

    class Meta:
        name = "EquipmentPlace_VersionStructure"

    equipment_positions: EquipmentPositionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "equipmentPositions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    place_equipments: EquipmentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "placeEquipments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
