from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .all_road_vehicle_category_enumeration import (
    AllRoadVehicleCategoryEnumeration,
)
from .deck_entrance_version_structure import DeckEntranceVersionStructure
from .vehicle_type_refs_rel_structure import VehicleTypeRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeckVehicleEntranceVersionStructure(DeckEntranceVersionStructure):
    """
    Type for a DECK VEHICLE ENTRANCE.

    Attributes:
        vehicle_types: TYPES OF VEHICLE that may use VEHICLE ENTRANCE.
        vehicle_categories: Vehicle categories that may use VEHICLE
            ENTRANCE.
    """

    class Meta:
        name = "DeckVehicleEntrance_VersionStructure"

    vehicle_types: VehicleTypeRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleTypes",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_categories: Sequence[AllRoadVehicleCategoryEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleCategories",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
